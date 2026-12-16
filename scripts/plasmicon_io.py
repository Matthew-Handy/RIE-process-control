"""
plasmicon_io.py - loaders for the four kinds of data file the FLRIE300-C RIE produces.

Each loader returns a pandas DataFrame with a real datetime index, so you can
line files up on the tool PC clock. All four formats have quirks; they are
handled here so you do not have to fight them in every script.

    load_datalog(path)              PLASMICON data log (DATALOG_YYYY-MM-DD.csv), 1 row/s
    load_graph_export(path, date)   PLASMICON graph right-click > export (.txt)
    load_oes_csv(path)              OES Capture disk log (.csv)
    load_oes_trend(path, date)      OES Capture Trend View export (.txt), 0.5 s/point

Needs: Python 3.9+, pandas, numpy  (pip install pandas numpy matplotlib)
"""
from __future__ import annotations

import re
from pathlib import Path

import numpy as np
import pandas as pd


# ---------------------------------------------------------------------------
# 1. PLASMICON DATALOG
# ---------------------------------------------------------------------------
def load_datalog(path: str | Path) -> pd.DataFrame:
    """PLASMICON data log.

    Quirks handled:
      * two '#' header lines before the column names
      * the degree sign in 'Water Temperature' is not UTF-8 (file is Windows-1252)
      * valve / enable columns are the strings TRUE / FALSE
      * pressures are in Torr; PRES2 (process gauge) floors at 5e-4 Torr
      * 'NaN' where OES Capture was not streaming
    Columns are renamed to short names (see SHORT_NAMES below); the rest keep
    their original names.
    """
    df = pd.read_csv(path, skiprows=2, encoding="cp1252", low_memory=False)
    df["Timestamp"] = pd.to_datetime(df["Timestamp"])
    df = df.set_index("Timestamp")
    for c in df.columns:
        if df[c].dtype == object:
            s = df[c].astype(str).str.strip().str.upper()
            if s.isin(["TRUE", "FALSE"]).all():
                df[c] = s == "TRUE"
            else:
                df[c] = pd.to_numeric(df[c], errors="coerce")
    df = df.rename(columns={k: v for k, v in SHORT_NAMES.items() if k in df.columns})
    # convenience columns in mTorr
    if "PRES2_Torr" in df:
        df["PRES2_mTorr"] = df["PRES2_Torr"] * 1000.0
    return df


SHORT_NAMES = {
    "PRES1 Pressure [Torr]": "PRES1_Torr",          # vacuum (Pirani/ion) gauge; only valid with gauge isolation valve open
    "PRES2 Pressure [Torr]": "PRES2_Torr",          # process (capacitance) gauge; good to ~1 mTorr at 8-10 mTorr
    "MFC01 flow measurement [sccm]": "MFC01_sccm",  # 'Ar' line (200 sccm MFC; manifold decides the gas)
    "MFC02 flow measurement [sccm]": "MFC02_sccm",
    "MFC03 flow measurement [sccm]": "MFC03_sccm",
    "MFC04 flow measurement [sccm]": "MFC04_sccm",  # CF4 line (50 sccm MFC)
    "RF1 output enable flag": "ICP_on",
    "RF1 power setpoint in Watts [W]": "ICP_set_W",
    "RF1 forward power in Watts [W]": "ICP_fwd_W",  # whole watts only; may just echo the setpoint
    "RF1 reflected power in Watts [W]": "ICP_refl_W",
    "RF2 output enable flag": "BIAS_on",
    "RF2 power setpoint in Watts [W]": "BIAS_set_W",
    "RF2 forward power in Watts [W]": "BIAS_fwd_W",
    "RF2 reflected power in Watts [W]": "BIAS_refl_W",
    "MATCH1 load capacitor position in % [%]": "MATCH1_load_pct",
    "MATCH1 tune capacitor position in % [%]": "MATCH1_tune_pct",
    "MATCH2 load capacitor position in % [%]": "MATCH2_load_pct",
    "MATCH2 tune capacitor position in % [%]": "MATCH2_tune_pct",
    "Water Flow [L/min]": "water_flow_Lpm",
    "Pump Contactor": "MECH1_on",
}


# ---------------------------------------------------------------------------
# 2. PLASMICON graph export (right-click a graph > export to clipboard > Notepad)
# ---------------------------------------------------------------------------
_UNIT_RE = re.compile(r"^\s*([-+0-9.eE]+)\s*([A-Za-z/%]*)\s*$")


def load_graph_export(path: str | Path, date: str) -> pd.DataFrame:
    """PLASMICON graph export.

    Quirks handled:
      * tab separated, one (Time, Value) column PAIR per trace
      * each trace has its own time column and its own start time
      * times are HH:MM:SS only (no date, 1 s resolution, ~2 samples per second
        so times repeat) -> pass the session date, e.g. "2026-12-09"
      * values carry units in the cell ("25.1 sccm", "5E-4 Torr", "100 W")
      * blank cells where a trace has fewer points; a trailing tab on every line
    Returns a LONG table: columns time, trace, value, unit.
    Use .pivot_table or the helper trace() below to get one series.
    """
    raw = pd.read_csv(path, sep="\t", dtype=str, keep_default_na=False)
    raw = raw.loc[:, ~raw.columns.str.startswith("Unnamed")]
    cols = list(raw.columns)
    frames = []
    for tcol, vcol in zip(cols[0::2], cols[1::2]):
        name = tcol.split(" - ", 1)[1].strip()
        t = raw[tcol].str.strip()
        v = raw[vcol].str.strip()
        keep = (t != "") & (v != "")
        t, v = t[keep], v[keep]
        m = v.str.extract(_UNIT_RE)
        frames.append(pd.DataFrame({
            "time": pd.to_datetime(date + " " + t),
            "trace": name,
            "value": pd.to_numeric(m[0], errors="coerce"),
            "unit": m[1].fillna(""),
        }))
    return pd.concat(frames, ignore_index=True)


def trace(long_df: pd.DataFrame, name_contains: str, per_second: bool = True) -> pd.Series:
    """Pick one trace out of load_graph_export() output by a piece of its name.
    per_second=True averages the repeated samples within each clock second."""
    sel = long_df[long_df["trace"].str.contains(name_contains, case=False, regex=False)]
    if sel["trace"].nunique() != 1:
        raise ValueError(f"'{name_contains}' matches {sorted(sel['trace'].unique())}")
    s = sel.set_index("time")["value"].sort_index()
    if per_second:
        s = s.groupby(level=0).mean()
    s.name = sel["trace"].iloc[0]
    return s


# ---------------------------------------------------------------------------
# 3. OES Capture disk log (.csv)
# ---------------------------------------------------------------------------
def load_oes_csv(path: str | Path) -> pd.DataFrame:
    """OES Capture disk log.

    Quirks handled:
      * 'Timestamp [Days]' is an Excel serial date (days since 1899-12-30)
      * every value is quoted
      * column names are 'stored name [wavelength nm]'; the stored names are
        stale (see data/oes_channel_map_both_sessions.csv)
      * "1000 ms" log interval actually gives ~1.5 s rows; there are gaps
    Counts are dark-subtracted, so values near 0 (even negative) = no light.
    """
    df = pd.read_csv(path)
    t = pd.to_datetime("1899-12-30") + pd.to_timedelta(df.pop("Timestamp [Days]").astype(float), unit="D")
    df.index = t.dt.round("10ms")
    df.index.name = "time"
    return df.apply(pd.to_numeric, errors="coerce")


# ---------------------------------------------------------------------------
# 4. OES Capture Trend View export (.txt)
# ---------------------------------------------------------------------------
def load_oes_trend(path: str | Path, date: str) -> pd.DataFrame:
    """OES Trend View export: tab separated (Time, Intensity) pairs per channel,
    times HH:MM:SS.s without a date. Returns a wide table (one column per channel)."""
    raw = pd.read_csv(path, sep="\t", dtype=str, keep_default_na=False)
    raw = raw.loc[:, ~raw.columns.str.startswith("Unnamed")]
    cols = list(raw.columns)
    out = {}
    for tcol, vcol in zip(cols[0::2], cols[1::2]):
        name = tcol.split(" - ", 1)[1].strip()
        keep = raw[tcol].str.strip() != ""
        idx = pd.to_datetime(date + " " + raw.loc[keep, tcol].str.strip())
        out[name] = pd.Series(pd.to_numeric(raw.loc[keep, vcol], errors="coerce").values, index=idx)
    return pd.DataFrame(out)


# ---------------------------------------------------------------------------
# small helpers
# ---------------------------------------------------------------------------
def on_periods(flag: pd.Series, min_len_s: float = 5.0) -> list[tuple[pd.Timestamp, pd.Timestamp]]:
    """Start/end times of the runs where a boolean series is True (e.g. ICP_on)."""
    f = flag.fillna(False).astype(bool)
    edges = f.astype(int).diff().fillna(0)
    starts = list(f.index[edges == 1])
    ends = list(f.index[edges == -1])
    if f.iloc[0]:
        starts.insert(0, f.index[0])
    if f.iloc[-1]:
        ends.append(f.index[-1])
    return [(a, b) for a, b in zip(starts, ends) if (b - a).total_seconds() >= min_len_s]
