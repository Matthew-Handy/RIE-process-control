"""Independent loaders for the 2026-12-16 plan review. Read-only on raw data. No code from the 12-15 audit is imported."""
from pathlib import Path
import numpy as np, pandas as pd

ROOT = Path(__file__).resolve().parents[3]
S1 = ROOT / "Session 1 12-2-26"
S2 = ROOT / "Session 2"
MAP = ROOT / "2026_Winter_Directed_Study" / "data" / "2026-12-09_W2_before_after_map.csv"
OUT = Path(__file__).resolve().parent
EXCEL0 = pd.Timestamp("1899-12-30")

def oes_disk(path):
    """OES Capture disk CSV -> DataFrame indexed by absolute timestamp, columns = wavelength strings (duplicates suffixed)."""
    d = pd.read_csv(path)
    t = EXCEL0 + pd.to_timedelta(d.iloc[:, 0].astype(float), unit="D")
    cols, seen = [], {}
    for c in d.columns[1:]:
        w = c.split("[")[-1].split()[0]
        seen[w] = seen.get(w, 0) + 1
        cols.append(w if seen[w] == 1 else f"{w}_{seen[w]}")
    out = d.iloc[:, 1:].astype(float)
    out.columns = cols
    out.index = pd.DatetimeIndex(t)
    return out

def s1_trend():
    raw = pd.read_csv(S1 / "S1_OES-trend.txt", sep="\t")
    names = {"Ar 1 reference": "750.6", "F-2": "685.3", "OH-related": "336.9", "F 1 emission": "703.4",
             "H-alpha": "656.5", "CO-related1": "297.7", "SiF candidate": "439.4", "CH-related": "387.2",
             "Ar": "706.9", "Ar/Siox": "420.0"}
    out = pd.DataFrame({w: raw[f"Intensity (Counts) - {n}"].astype(float) for n, w in names.items()})
    out.index = pd.to_datetime("2026-12-02 " + raw.iloc[:, 0].astype(str))
    return out

def s1_datalog():
    d = pd.read_csv(S1 / "DATALOG_2026-12-02.csv", encoding="cp1252", skiprows=2, low_memory=False)
    d.index = pd.to_datetime(d["Timestamp"])
    return d

def graph_export(path, day="2026-12-09"):
    """PLASMICON graph clipboard export -> dict name -> Series (time index, float; unit stripped)."""
    df = pd.read_csv(path, sep="\t", dtype=str, keep_default_na=False)
    out = {}
    cols = [c for c in df.columns if not c.startswith("Unnamed")]
    for j in range(0, len(cols) - 1, 2):
        name = cols[j].split(" - ", 1)[1]
        x, y = df[cols[j]], df[cols[j + 1]]
        ok = (x != "") & (y != "")
        out[name] = pd.Series([float(v.split()[0]) for v in y[ok]], index=pd.to_datetime(day + " " + x[ok]))
    return out

def rel(df, t0):
    o = df.copy()
    o.index = (df.index - t0).total_seconds()
    return o

def win(x, a, b):
    return x[(x.index >= a) & (x.index < b)]
