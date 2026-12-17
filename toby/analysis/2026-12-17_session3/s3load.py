"""Loaders for Session 3 (2026-12-17) analysis. Read-only on raw data."""
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent
WS = HERE.parents[1]
ROOT = WS.parent
D3 = WS / "data" / "2026-12-17_session3"
S1 = ROOT / "Session 1 12-2-26"
S2 = ROOT / "Session 2"
EXCEL0 = pd.Timestamp("1899-12-30")
NAME2WL = {"Ar 1 reference": "750.6", "F-2": "685.3", "OH-related": "336.9", "F 1 emission": "703.4",
           "H-alpha": "656.5", "H-beta": "700.6", "CO-related1": "297.7", "SiF candidate": "439.4",
           "CO-related2": "451.0", "CH-related": "387.2", "Ar": "706.9", "Ar/Siox": "420.0"}

def datalog(path):
    d = pd.read_csv(path, encoding="latin-1", skiprows=2, low_memory=False)
    d.index = pd.to_datetime(d["Timestamp"])
    d = d.drop(columns=["Timestamp"])
    ren = {}
    for c in d.columns:
        s = c
        if s.startswith("OES Channel "):
            s = "OES " + s[len("OES Channel "):].split(" [")[0]
        ren[c] = s
    d = d.rename(columns=ren)
    for c in d.columns:
        if d[c].dtype == object:
            u = set(d[c].dropna().astype(str).unique())
            if u <= {"TRUE", "FALSE", "True", "False"}:
                d[c] = d[c].astype(str).str.upper().eq("TRUE")
    return d

def oes_disk(path):
    d = pd.read_csv(path)
    t = EXCEL0 + pd.to_timedelta(d.iloc[:, 0].astype(float), unit="D")
    out = d.iloc[:, 1:].astype(float)
    out.columns = [c.split("[")[-1].split()[0] for c in d.columns[1:]]
    out.index = pd.DatetimeIndex(t)
    return out

def trend(path, day):
    raw = pd.read_csv(path, sep="\t", dtype=str, keep_default_na=False)
    cols = [c for c in raw.columns if not c.startswith("Unnamed")]
    out = {}
    for j in range(0, len(cols) - 1, 2):
        name = cols[j].split(" - ", 1)[1]
        x, y = raw[cols[j]], raw[cols[j + 1]]
        ok = (x != "") & (y != "")
        out[NAME2WL.get(name, name)] = pd.Series(y[ok].astype(float).values, index=pd.to_datetime(day + " " + x[ok]))
    return pd.DataFrame(out)

def snapshot(path):
    d = pd.read_csv(path, skiprows=6)
    d.columns = ["wl", "I"]
    return d.astype(float)

def rel(df, t0):
    o = df.copy(); o.index = (df.index - t0).total_seconds(); return o
