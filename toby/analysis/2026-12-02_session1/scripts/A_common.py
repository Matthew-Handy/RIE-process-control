"""Shared loaders for Session 1 (2026-12-02) agent-A analysis.

Raw files are read-only inputs. Nothing here writes to the raw folder.
The '#User:' header line of the DATALOG is skipped and never echoed.
"""
from pathlib import Path
import numpy as np
import pandas as pd

DATE = "2026-12-02"

# Stale channel label -> (wavelength set today [nm], taken from the OES CSV header,
#                         assignment by position (unconfirmed), used?)
CHANNELS = [
    # label,            nm,    aligned column,   what it is pointed at,                      used
    ("Ar 1 reference", 750.6, "oes_750p6",   "Ar I 750.4 (reference, red)",                True),
    ("F-2",            685.3, "oes_685p3",   "F I 685.6 (second F line)",                  True),
    ("OH-related",     336.9, "oes_336p9",   "N2 337.1 band (air). NOT OH",                True),
    ("F 1 emission",   703.4, "oes_703p4",   "F I 703.7 (main F line)",                    True),
    ("H-alpha",        656.5, "oes_656p5",   "H-alpha 656.3 (water / hydrogen)",           True),
    ("H-beta",         179.8, "oes_179p8_a", "unused (left at 179.8 nm). NOT H-beta",      False),
    ("CO-related1",    297.7, "oes_297p7",   "CO 297.7 candidate (oxide product)",         True),
    ("SiF candidate",  439.4, "oes_439p4",   "SiF 440 / Ar II, undecided",                 True),
    ("CO-related2",    179.8, "oes_179p8_b", "unused (left at 179.8 nm)",                  False),
    ("CH-related",     387.2, "oes_387p2",   "CN 387-388 band (N + C). NOT CH",            True),
    ("Ar",             706.9, "oes_706p9",   "Ar I 706.7 (partner for the F lines)",       True),
    ("Ar/Siox",        420.0, "oes_420p0",   "Ar I 420.1 (blue, fringe channel)",          True),
]
LABELS = [c[0] for c in CHANNELS]
OESCOLS = [c[2] for c in CHANNELS]
LABEL2COL = {c[0]: c[2] for c in CHANNELS}

# DATALOG column -> clean name
RENAME = {
    "PRES1 Pressure [Torr]": "pres1_raw_torr",
    "PRES2 Pressure [Torr]": "pres2_torr",
    "Water Flow [L/min]": "water_flow_lpm",
    "VE01 Valve (T=Open, F=Closed)": "ve01_open",
    "VE02 Valve (T=Open, F=Closed)": "ve02_open",
    "VE03 Valve (T=Open, F=Closed)": "ve03_open",
    "VE04 Valve (T=Open, F=Closed)": "ve04_open",
    "VE05 Valve (T=Open, F=Closed)": "ve05_vent_open",
    "Pump Contactor": "pump_contactor",
    "MATCH1 load capacitor position in % [%]": "match1_icp_load_pct",
    "MATCH1 tune capacitor position in % [%]": "match1_icp_tune_pct",
    "MATCH2 load capacitor position in % [%]": "match2_bias_load_pct",
    "MATCH2 tune capacitor position in % [%]": "match2_bias_tune_pct",
    "MFC01 flow measurement [sccm]": "mfc01_ar_sccm",
    "MFC02 flow measurement [sccm]": "mfc02_sccm",
    "MFC03 flow measurement [sccm]": "mfc03_sccm",
    "MFC04 flow measurement [sccm]": "mfc04_cf4_sccm",
    "RF1 output enable flag": "rf1_icp_enable",
    "RF1 power setpoint in Watts [W]": "rf1_icp_sp_w",
    "RF1 forward power in Watts [W]": "rf1_icp_fwd_w",
    "RF1 reflected power in Watts [W]": "rf1_icp_ref_w",
    "RF2 output enable flag": "rf2_bias_enable",
    "RF2 power setpoint in Watts [W]": "rf2_bias_sp_w",
    "RF2 forward power in Watts [W]": "rf2_bias_fwd_w",
    "RF2 reflected power in Watts [W]": "rf2_bias_ref_w",
    "Throttle Valve Reported Position": "substrate_pos_mm_inferred",
    "Throttle Valve Current Velocity": "substrate_velocity_inferred",
}

PRES2_LO_CLAMP = 5.0e-4   # Torr, lowest value the log ever shows
PRES2_HI_CLAMP = 9.999    # Torr, highest value the log ever shows
PRES1_PLACEHOLDER_MAX = 1e-9  # isolated gauge reads ~5.95e-11 (not a pressure)
SCCM_TO_TORR_L_S = 760.0 / 60000.0  # 1 sccm = 0.012667 Torr.L/s (at 0 C)


def load_datalog(raw_dir):
    """PLASMICON data log. Returns DataFrame indexed by PC timestamp, original
    row order kept, plus the raw header list."""
    path = Path(raw_dir) / f"DATALOG_{DATE}.csv"
    df = pd.read_csv(path, skiprows=2, encoding="latin-1")
    raw_cols = list(df.columns)
    ren = dict(RENAME)
    for c in df.columns:
        if c.startswith("OES Channel "):
            label = c[len("OES Channel "):].split(" [")[0]
            ren[c] = LABEL2COL[label]
        elif c.startswith("Water Temperature"):
            ren[c] = "water_temp_c"
    df = df.rename(columns=ren)
    df["time_pc"] = pd.to_datetime(df["Timestamp"])
    df = df.drop(columns=["Timestamp"]).set_index("time_pc")
    return df, raw_cols


def load_oes_csv(raw_dir):
    """OES Capture disk channel log. Timestamp is in days since 1899-12-30."""
    path = Path(raw_dir) / f"OES_{DATE}_S1_RUN1.csv"
    o = pd.read_csv(path)
    raw_cols = list(o.columns)
    ren = {raw_cols[0]: "days"}
    for c in raw_cols[1:]:
        ren[c] = LABEL2COL[c.split(" [")[0]]
    o = o.rename(columns=ren)
    o["time_pc"] = pd.Timestamp("1899-12-30") + pd.to_timedelta(o["days"], unit="D")
    return o.set_index("time_pc"), raw_cols


def load_trend(raw_dir):
    """OES Trend View clipboard export (tab separated, one Time/Intensity pair
    per channel, HH:MM:SS.s with 0.1 s resolution, no date)."""
    path = Path(raw_dir) / "S1_OES-trend.txt"
    tr = pd.read_csv(path, sep="\t")
    raw_cols = [c for c in tr.columns if not c.startswith("Unnamed")]
    tcols = [c for c in raw_cols if c.startswith("Time - ")]
    same_time = all((tr[tcols[0]] == tr[c]).all() for c in tcols)
    out = pd.DataFrame({LABEL2COL[l]: tr[f"Intensity (Counts) - {l}"] for l in LABELS})
    out["time_pc"] = pd.to_datetime(DATE + " " + tr[tcols[0]])
    return out.set_index("time_pc"), raw_cols, same_time


def hms(ts, dec=1):
    """Timestamp -> 'HH:MM:SS.s' string."""
    if ts is None or pd.isna(ts):
        return ""
    s = pd.Timestamp(ts).strftime("%H:%M:%S.%f")
    return s[: 9 + dec] if dec else s[:8]


def match_rows(values, table, abs_tol=0.0051, rel_tol=1e-5):
    """Index of the row of `table` (n x k array) equal to `values` (k,) within
    rounding (trend export has 2 decimals, DATALOG 6 significant digits)."""
    tol = abs_tol + rel_tol * np.abs(values)
    m = np.where(np.all(np.abs(table - values) <= tol, axis=1))[0]
    return m
