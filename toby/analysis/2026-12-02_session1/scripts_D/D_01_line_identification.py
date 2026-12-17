"""D_01: instrument line shape and wavelength offset, and line candidates for every OES channel.

Inputs (read-only):
  - archive snapshot spectra (RIE_OES_SOP_Fall_Archive, read only, never written)
  - NIST ASD downloads saved in tables_D/nist_raw/ (fetched 2026-12-02, tab-delimited)
  - molecular band heads typed below with their sources (see MOL_BANDS)
Outputs: tables_D/D_instrument_lines.csv, D_instrument_summary.json, D_line_candidates.csv,
         D_archive_window_levels.csv, figures_D/D1_windows_on_archive_spectra.png

Run: python D_01_line_identification.py   (from any folder; paths are absolute below; plain python)
"""
import json, glob, os, re
import numpy as np, pandas as pd
from scipy.optimize import curve_fit
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = r"C:/Users/lingtg/Desktop/NE490 RIE"
ARCH = ROOT + "/RIE_OES_SOP_Fall_Archive"
OUT = ROOT + "/2026_Winter_Directed_Study/analysis/2026-12-02_session1"
TD, FD = OUT + "/tables_D", OUT + "/figures_D"
CM_TO_EV = 1 / 8065.544

SPECTRA = {
    "Sept14_MidBackside_100ms": ARCH + "/Wafer_1_data/Mid Backside Run.csv",
    "Lab3_after_start_N2rich_100ms": ARCH + "/Lab 3/analysis_generated/extracted/Wafer 2/Wafer2_after_start.csv",
    "Lab3_10min_100ms": ARCH + "/Lab 3/analysis_generated/extracted/Wafer 2/wafer2_front_10min.csv",
    "Lab3_end_100ms": ARCH + "/Lab 3/analysis_generated/extracted/Wafer 2/Wafer2_end.csv",
}

def load_spec(p):
    d = pd.read_csv(p, skiprows=6)
    d.columns = ["wl", "c"]
    return d.wl.values.astype(float), d.c.values.astype(float)

# Session 1 channels: (row, stale name, stored nm, instructed nm, pixel from photo 20 where seen)
CHANNELS = [
    (1, "Ar 1 reference", 750.6, 750.3), (2, "F-2", 685.3, 685.6), (3, "OH-related", 336.9, 336.9),
    (4, "F 1 emission", 703.4, 703.4), (5, "H-alpha", 656.5, 656.3), (6, "H-beta", 179.8, None),
    (7, "CO-related1", 297.7, 297.5), (8, "SiF candidate", 439.4, 439.6), (9, "CO-related2", 179.8, None),
    (10, "CH-related", 387.2, 387.4), (11, "Ar", 706.9, 706.6), (12, "Ar/Siox", 420.0, 420.0),
]

# ---------------------------------------------------------------- 1. instrument function
def gauss_lin(x, a, x0, w, b0, b1):
    return a * np.exp(-4 * np.log(2) * (x - x0) ** 2 / w ** 2) + b0 + b1 * (x - x0)

# isolated Ar I lines (NIST air wavelengths, from tables_D/nist_raw/full_ArI_280_930.tsv)
AR_ISO = [696.5431, 738.3980, 763.5106, 794.8176, 826.4522, 842.4648, 852.1442, 912.2967, 922.4499,
          714.7042, 727.2936, 801.4786, 415.8590, 404.4418]

def fit_line(wl, c, lam, half=2.5):
    m = (wl > lam - half) & (wl < lam + half)
    x, y = wl[m], c[m]
    if len(x) < 8 or y.max() < 150:
        return None
    p0 = [y.max() - np.median(y), x[np.argmax(y)], 1.5, np.median(y), 0]
    try:
        p, cov = curve_fit(gauss_lin, x, y, p0=p0, maxfev=20000)
    except Exception:
        return None
    if not (0.4 < p[2] < 6) or p[0] <= 0:
        return None
    return dict(nist_nm=lam, fit_center_nm=p[1], offset_nm=p[1] - lam, fwhm_nm=abs(p[2]), peak_counts=p[0],
                snr=p[0] / max(np.std(y - gauss_lin(x, *p)), 1))

rows = []
for name, path in SPECTRA.items():
    wl, c = load_spec(path)
    for lam in AR_ISO:
        r = fit_line(wl, c, lam)
        if r and r["snr"] > 8:
            r["spectrum"] = name
            rows.append(r)
inst = pd.DataFrame(rows)
inst.to_csv(TD + "/D_instrument_lines.csv", index=False)

wl0, _ = load_spec(SPECTRA["Sept14_MidBackside_100ms"])
pitch = np.gradient(wl0)
good = inst[inst.snr > 15]
fw = np.polyfit(good.nist_nm, good.fwhm_nm, 1)
of = np.polyfit(good.nist_nm, good.offset_nm, 1)
summary = dict(
    n_pixels=len(wl0), first_nm=wl0[0], last_nm=wl0[-1],
    pitch_nm_at={str(l): round(float(np.interp(l, wl0, pitch)), 3) for l in [300, 400, 500, 600, 700, 750]},
    fwhm_median_nm=round(float(good.fwhm_nm.median()), 2),
    fwhm_range_nm=[round(float(good.fwhm_nm.min()), 2), round(float(good.fwhm_nm.max()), 2)],
    fwhm_linear_fit_nm=dict(slope=float(fw[0]), intercept=float(fw[1])),
    offset_median_nm=round(float(good.offset_nm.median()), 3),
    offset_red_650_780_median_nm=round(float(good[(good.nist_nm > 650) & (good.nist_nm < 780)].offset_nm.median()), 3),
    offset_note="Instrument reads LOW in the red by about this much (apparent = NIST + offset). Below 600 nm not measured "
                "reliably (only Ar I 404.44, probably blended with the N2 405.9 band); treat as unknown +/-0.4 nm.",
    offset_by_line=good.groupby("nist_nm").offset_nm.median().round(3).to_dict(),
    fwhm_by_line=good.groupby("nist_nm").fwhm_nm.median().round(2).to_dict(),
    n_fits=int(len(good)),
    note="FWHM and offset from Gaussian+linear fits to isolated Ar I lines in four archive snapshots (same device, "
         "same 3648-pixel grid as Session 1: photo 20 pixels 817/1984/942 = 387.16/706.89/419.99 nm on this grid).",
)
json.dump(summary, open(TD + "/D_instrument_summary.json", "w"), indent=1)
print(json.dumps(summary, indent=1))

def fwhm_at(l):
    return float(np.clip(np.polyval(fw, l), good.fwhm_nm.min(), good.fwhm_nm.max()))

RED = good[(good.nist_nm > 650) & (good.nist_nm < 780)]
RED_OFFSET = float(RED.offset_nm.median())

def offset_at(l):
    """apparent (instrument) position = true + offset. Measured only in the red (650-780 nm, Ar I lines);
    elsewhere unknown (+/-0.4 nm), taken as 0. The 404.4 nm point is not used (likely blended with N2 405.9)."""
    return RED_OFFSET if l > 600 else 0.0

def window_pixels(stored):
    i = int(np.argmin(abs(wl0 - stored)))
    return wl0[i - 3:i + 4], i

def capture(line_true, stored):
    """Fraction of a line's peak height that the 7-px Average window returns."""
    pix, _ = window_pixels(stored)
    app = line_true + offset_at(line_true)
    w = fwhm_at(line_true)
    return float(np.mean(np.exp(-4 * np.log(2) * (pix - app) ** 2 / w ** 2)))

# ---------------------------------------------------------------- 2. NIST atomic candidates
def read_nist(p):
    d = pd.read_csv(p, sep="\t", dtype=str)
    d = d.loc[:, ~d.columns.str.startswith("Unnamed")]
    for col in d.columns:
        d[col] = d[col].str.strip('"=')
    return d

frames = []
for p in glob.glob(TD + "/nist_raw/w_*.tsv"):
    d = read_nist(p)
    if "element" not in d.columns:
        continue
    frames.append(d)
nist = pd.concat(frames).drop_duplicates()
nist["wl"] = pd.to_numeric(nist["obs_wl_air(nm)"].replace("", np.nan), errors="coerce").fillna(
    pd.to_numeric(nist["ritz_wl_air(nm)"].str.replace("+", "", regex=False), errors="coerce"))
nist["intens_num"] = pd.to_numeric(nist["intens"].str.extract(r"(\d+\.?\d*)")[0], errors="coerce")
nist["Ek_eV"] = pd.to_numeric(nist["Ek(cm-1)"].str.extract(r"(\d+\.?\d*)")[0], errors="coerce") * CM_TO_EV
nist["Aki"] = pd.to_numeric(nist["Aki(s^-1)"], errors="coerce")
ion = {"1": "I", "2": "II"}
nist["species"] = nist["element"] + " " + nist["sp_num"].map(ion)
nist["transition"] = (nist["conf_i"] + " " + nist["term_i"] + " J=" + nist["J_i"] + " - " + nist["conf_k"] + " "
                      + nist["term_k"] + " J=" + nist["J_k"])

# ---------------------------------------------------------------- 3. molecular band heads (typed, with source)
# deg: V = degraded to the violet (head at the long-wavelength edge, tail runs to SHORTER wavelength)
LK = "Lofthus & Krupenie 1977, JPCRD 6, 113 (fetched, OCR of tables)"
MOL_BANDS = [
    # N2 second positive C-B, Table 29 (V)
    ("N2 2nd pos (0,0)", 337.13, "V", LK + " Table 29"), ("N2 2nd pos (1,1)", 333.89, "V", LK + " Table 29"),
    ("N2 2nd pos (2,0)", 297.68, "V", LK + " Table 29"), ("N2 2nd pos (3,1)", 296.20, "V", LK + " Table 29"),
    ("N2 2nd pos (4,2)", 295.32, "V", LK + " Table 29"),
    ("N2 2nd pos (4,7)", 385.79, "V", LK + " Table 29"), ("N2 2nd pos (3,6)", 389.46, "V", LK + " Table 29"),
    ("N2 2nd pos (2,6)", 420.05, "V", LK + " Table 29 (label inferred from sequence order)"),
    ("N2 2nd pos (3,7)", 414.18, "V", LK + " Table 29"), ("N2 2nd pos (1,5)", 426.97, "V", LK + " Table 29"),
    ("N2 2nd pos (0,4)", 434.36, "V", LK + " Table 29"), ("N2 2nd pos (4,9)", 435.50, "V", LK + " Table 29"),
    ("N2 2nd pos (3,8)", 441.67, "V", LK + " Table 29 (OCR digit unclear: 441x.7 A)"),
    # N2 first positive B-A, Table 28, P1 heads
    ("N2 1st pos (7,4)", 654.49, "V", LK + " Table 28"), ("N2 1st pos (6,3)", 662.36, "V", LK + " Table 28"),
    ("N2 1st pos (10,8)", 685.93, "V", LK + " Table 28"), ("N2 1st pos (3,0)", 687.52, "V", LK + " Table 28"),
    ("N2 1st pos (9,7)", 695.77, "V", LK + " Table 28"), ("N2 1st pos (8,6)", 705.95, "V", LK + " Table 28"),
    ("N2 1st pos (7,5)", 716.48, "V", LK + " Table 28"), ("N2 1st pos (10,9)", 747.90, "V", LK + " Table 28"),
    ("N2 1st pos (4,2)", 750.47, "V", LK + " Table 28"), ("N2 1st pos (5,3)", 738.72, "V", LK + " Table 28"),
    # N2+ first negative B-X, Table 42 (V)
    ("N2+ 1st neg (0,0)", 391.44, "V", LK + " Table 42"), ("N2+ 1st neg (1,1)", 388.43, "V", LK + " Table 42"),
    ("N2+ 1st neg (2,2)", 385.79, "V", LK + " Table 42"), ("N2+ 1st neg (2,3)", 419.91, "V", LK + " Table 42"),
    ("N2+ 1st neg (1,2)", 423.65, "V", LK + " Table 42"), ("N2+ 1st neg (0,1)", 427.81, "V", LK + " Table 42"),
    # CN violet B-X
    ("CN violet (0,0)", 388.34, "V", "Brooke et al. 2014 arXiv:1408.3828 (snippet: heads 3883 and 3871 A)"),
    ("CN violet (1,1)", 387.14, "V", "Brooke et al. 2014 arXiv:1408.3828 (snippet)"),
    ("CN violet (2,2)", 386.19, "V", "recall (Pearse & Gaydon); not verified"),
    # CO
    ("CO 3rd pos b-a (0,1)", 297.7, "V", "Krupenie 1966 NSRDS-NBS 5 (fetched text: '0-1 band at 2977 A')"),
    ("CO Angstrom B-A (0,0)", 451.1, "V", "Krupenie 1966 NSRDS-NBS 5 (fetched text: 4511 A)"),
    ("CO Angstrom B-A (0,1)", 483.5, "V", "Krupenie 1966 NSRDS-NBS 5 Table 6 (fetched, OCR)"),
    ("CO Angstrom B-A (0,2)", 519.8, "V", "Krupenie 1966 NSRDS-NBS 5 Table 6 (fetched, OCR)"),
    ("CO Angstrom B-A (0,3)", 561.0, "V", "Krupenie 1966 NSRDS-NBS 5 (fetched text: 5610 A)"),
    ("CO Angstrom B-A (0,5)", 662.0, "V", "Krupenie 1966 NSRDS-NBS 5 (fetched text: 6620 A)"),
    # SiF
    ("SiF A-X (0,0)", 436.8, "?", "RSC Faraday Trans. 2 82, 937 (1986) (search snippet)"),
    ("SiF ~440 nm feature", 440.0, "?", "US patents 4637938 / endpoint patents (search snippet)"),
    # recall-only bands, flagged
    ("NH A-X (0,0)", 336.0, "?", "recall; not verified"), ("OH A-X (0,0)", 308.9, "?", "recall; not verified"),
    ("CH A-X (0,0)", 431.4, "?", "recall; not verified"), ("C2 Swan (0,0)", 516.5, "?", "recall; not verified"),
]

def band_capture(head, deg, stored, extent=4.0):
    """Crude: a violet-degraded band = flat-topped emission from head-extent to head (no rotational model)."""
    pix, _ = window_pixels(stored)
    xs = np.linspace(head - extent, head, 200) if deg == "V" else np.linspace(head - 1, head + 1, 50)
    w = fwhm_at(head)
    app = xs + offset_at(head)
    k = np.exp(-4 * np.log(2) * (pix[:, None] - app[None, :]) ** 2 / w ** 2)
    return float(k.mean())

cands = []
for row, name, stored, instr in CHANNELS:
    if stored < 200:
        continue
    lo, hi = stored - 3.5, stored + 3.5
    sub = nist[(nist.wl > lo) & (nist.wl < hi)].copy()
    for _, l in sub.iterrows():
        cap = capture(l.wl, stored)
        if cap < 0.02:
            continue
        if not (l.intens_num >= 1) and not (l.Aki > 0):
            continue
        cands.append(dict(row=row, name=name, stored_nm=stored, instructed_nm=instr, kind="atomic (NIST ASD)",
                          species=l.species, line_nm=round(l.wl, 4), delta_nm=round(l.wl - stored, 3),
                          nist_rel_intensity=l.intens, Aki_s=l.Aki, upper_level_eV=round(l.Ek_eV, 3) if l.Ek_eV == l.Ek_eV else None,
                          transition=l.transition, window_capture=round(cap, 3),
                          source="NIST ASD v5 lines query (fetched 2026-12-02)"))
    for b, head, deg, src in MOL_BANDS:
        if abs(head - stored) < 6:
            cap = band_capture(head, deg, stored)
            if cap < 0.02:
                continue
            cands.append(dict(row=row, name=name, stored_nm=stored, instructed_nm=instr, kind="molecular band head",
                              species=b, line_nm=head, delta_nm=round(head - stored, 2), nist_rel_intensity="",
                              Aki_s=None, upper_level_eV=None, transition="degraded " + deg,
                              window_capture=round(cap, 3), source=src))
cd = pd.DataFrame(cands)
# plausibility class: neutral atoms of the feed/wafer/air/water first; Ar II possible in an ICP; other ions with
# upper levels of 20-35 eV are not expected to matter in a 100 W, ~8 mTorr CF4/Ar plasma (judgment, see report)
PLAUS = {"Ar I": 1, "F I": 1, "H I": 1, "O I": 1, "N I": 2, "C I": 2, "Si I": 2, "Ar II": 3}
def plaus(r):
    if r.kind != "atomic (NIST ASD)":
        return 1
    return PLAUS.get(r.species, 4)
cd["plausibility_class"] = cd.apply(plaus, axis=1)
cd["nist_int_num"] = pd.to_numeric(cd.nist_rel_intensity.astype(str).str.extract(r"(\d+\.?\d*)")[0], errors="coerce")
atom = cd.kind.str.startswith("atomic")
cd = cd[~atom | cd.nist_int_num.notna()]                      # drop atomic lines NIST gives no intensity for
cd = cd.drop_duplicates(["row", "species", "line_nm"])
cd["rank_in_species"] = cd.groupby(["row", "species"]).nist_int_num.rank(ascending=False, method="first")
cd = cd[(cd.kind != "atomic (NIST ASD)") | (cd.rank_in_species <= 3)]
cd = cd.sort_values(["row", "plausibility_class", "window_capture"], ascending=[True, True, False])
cd.to_csv(TD + "/D_line_candidates.csv", index=False)
EXPECT = {1: ["Ar I"], 2: ["F I"], 4: ["F I"], 5: ["H I"], 11: ["Ar I"], 12: ["Ar I"]}
for r, sps in EXPECT.items():
    for sp in sps:
        assert ((cd.row == r) & (cd.species == sp)).any(), (r, sp)

# ---------------------------------------------------------------- 3b. instrument-scale peak positions in archive spectra
TARGETS = [("Ar I 750.39 (+751.47 blend)", 750.39), ("Ar I 706.72", 706.72), ("F I 703.75", 703.75),
           ("F I 685.60", 685.60), ("H I 656.28", 656.28), ("Ar I 696.54", 696.54), ("Ar I 763.51", 763.51),
           ("Ar I 811.53", 811.53), ("Ar I 419.83/420.07", 419.95), ("N2 2nd pos (0,0) 337.13", 337.13),
           ("N2 2nd pos (2,0) 297.68 / CO 297.7", 297.68), ("387-388 blob (CN/N2/N2+)", 388.0),
           ("N2 2nd pos (0,4) 434.36 blob", 434.36), ("O I 777.19-777.54 triplet", 777.3),
           ("O I 844.64", 844.64), ("N2 1st pos (3,0) 687.52", 687.52), ("N2 1st pos (6,3) 662.36", 662.36)]
pk = []
for name, path in SPECTRA.items():
    wl, c = load_spec(path)
    for tname, lam in TARGETS:
        r = fit_line(wl, c, lam, half=2.2)
        if r is None:
            continue
        pk.append(dict(spectrum=name, feature=tname, ref_nm=lam, instrument_peak_nm=round(r["fit_center_nm"], 2),
                       apparent_minus_ref_nm=round(r["offset_nm"], 2), fwhm_nm=round(r["fwhm_nm"], 2),
                       peak_counts=round(r["peak_counts"]), fit_snr=round(r["snr"], 1)))
pk = pd.DataFrame(pk)
pk.to_csv(TD + "/D_archive_peak_positions.csv", index=False)
print(pk.to_string())

# ---------------------------------------------------------------- 3c. stored vs instructed windows, measured on the archive spectra
def wmean(wl, c, lam):
    i = int(np.argmin(abs(wl - lam)))
    return float(c[i - 3:i + 4].mean()), i
ts = []
for row, name, stored, instr in CHANNELS:
    if instr is None:
        continue
    d = dict(row=row, name=name, instructed_nm=instr, stored_nm=stored,
             instructed_pixel=int(np.argmin(abs(wl0 - instr))), stored_pixel=int(np.argmin(abs(wl0 - stored))),
             instructed_fractional_pixel=round(float(np.interp(instr, wl0, np.arange(len(wl0)))), 2))
    d["pixel_shift"] = d["stored_pixel"] - d["instructed_pixel"]
    d["shift_nm"] = round(float(wl0[d["stored_pixel"]] - wl0[d["instructed_pixel"]]), 3)
    for k, (wl, c) in specs_all.items() if False else []:
        pass
    ts.append(d)
ts = pd.DataFrame(ts)
specs_all = {k: load_spec(v) for k, v in SPECTRA.items()}
for k, (wl, c) in specs_all.items():
    vals = []
    for _, r in ts.iterrows():
        a, _ = wmean(wl, c, wl0[r.stored_pixel])
        b, _ = wmean(wl, c, wl0[r.instructed_pixel])
        vals.append(round(100 * (a / b - 1), 1) if abs(b) > 50 else np.nan)
    ts["stored_vs_instructed_pct_" + k] = vals
ts.to_csv(TD + "/D_typed_vs_stored.csv", index=False)
print(ts.to_string())

# ---------------------------------------------------------------- 3d. line excess above a local band/continuum base
def excess(wl, c, lam):
    i = int(np.argmin(abs(wl - lam)))
    win = c[i - 3:i + 4].mean()
    L = (wl > lam - 4.5) & (wl < lam - 1.6)
    R = (wl > lam + 1.6) & (wl < lam + 4.5)
    if L.sum() < 3 or R.sum() < 3:
        return win, np.nan
    xl, yl = wl[L][np.argmin(c[L])], c[L].min()
    xr, yr = wl[R][np.argmin(c[R])], c[R].min()
    base = yl + (yr - yl) * (lam - xl) / (xr - xl)
    return win, base
ex = []
for row, name, stored, instr in CHANNELS:
    if stored < 200:
        continue
    d = dict(row=row, name=name, stored_nm=stored)
    for k, (wl, c) in specs_all.items():
        win, base = excess(wl, c, stored)
        d[k + "_window"] = round(win)
        d[k + "_base"] = round(base) if base == base else None
        d[k + "_line_fraction"] = round(1 - base / win, 2) if (base == base and win > 100) else None
    ex.append(d)
ex = pd.DataFrame(ex)
ex.to_csv(TD + "/D_window_line_vs_base.csv", index=False)
print(ex.to_string())

# ---------------------------------------------------------------- 4. window levels in archive spectra
lev = []
specs = {k: load_spec(v) for k, v in SPECTRA.items()}
for row, name, stored, instr in CHANNELS:
    if stored < 200:
        continue
    pix, i = window_pixels(stored)
    d = dict(row=row, name=name, stored_nm=stored, pixel=i)
    for k, (wl, c) in specs.items():
        d[k + "_window_mean"] = round(float(c[i - 3:i + 4].mean()), 1)
        # local minimum within +/-6 nm as a crude continuum/base level
        m = (wl > stored - 6) & (wl < stored + 6)
        d[k + "_local_floor"] = round(float(np.percentile(c[m], 5)), 1)
    lev.append(d)
lev = pd.DataFrame(lev)
lev.to_csv(TD + "/D_archive_window_levels.csv", index=False)

# ---------------------------------------------------------------- 5. figure: windows on archive spectra
fig, axs = plt.subplots(4, 3, figsize=(15, 13))
used = [ch for ch in CHANNELS if ch[2] > 200]
for ax, (row, name, stored, instr) in zip(axs.flat, used):
    for k, ls in zip(["Sept14_MidBackside_100ms", "Lab3_after_start_N2rich_100ms", "Lab3_end_100ms"], ["-", "-", "--"]):
        wl, c = specs[k]
        m = (wl > stored - 9) & (wl < stored + 9)
        y = c[m]
        ax.plot(wl[m], y / max(y.max(), 1), ls, lw=1, label=k.replace("_100ms", ""))
    pix, _ = window_pixels(stored)
    ax.axvspan(pix[0], pix[-1], color="orange", alpha=0.3, label="7-px window")
    sub = cd[(cd.row == row)].head(8)
    for _, r in sub.iterrows():
        col = "k" if r.kind.startswith("atomic") else "r"
        ax.axvline(r.line_nm, color=col, lw=0.7, ls=":")
        ax.text(r.line_nm, 1.02, r.species.split(" (")[0][:10], rotation=90, fontsize=6, color=col, va="bottom")
    ax.set_title(f"row {row} '{name}' stored {stored} nm", fontsize=9)
    ax.set_ylim(0, 1.35)
    ax.set_xlabel("instrument wavelength (nm)")
for ax in axs.flat[len(used):]:
    ax.axis("off")
axs.flat[0].legend(fontsize=6, loc="upper left")
fig.suptitle("D1. Session 1 windows on last quarter's saved spectra (same spectrometer, same pixel grid). Each trace "
             "normalised to its max in the panel.\nBlack dotted = NIST atomic lines, red dotted = molecular band heads "
             "(true wavelengths; the instrument reads ~0.4 nm low at 650-780 nm (median -0.41), see D_instrument_summary.json).", fontsize=9)
fig.tight_layout(rect=[0, 0, 1, 0.95])
fig.savefig(FD + "/D1_windows_on_archive_spectra.png", dpi=130)
print(cd.groupby("row").head(6)[["row", "stored_nm", "species", "line_nm", "delta_nm", "window_capture", "nist_rel_intensity", "upper_level_eV"]].to_string())
print(lev.to_string())

# ---------------------------------------------------------------- 6. candidate positions for the two free rows (6, 9) and later sets
NEW = [("O I 777.19/777.42/777.54", 777.4), ("O I 844.64", 844.6), ("Ar I 811.53", 811.5), ("Si I 288.16", 288.2),
       ("Si I 251.6 group", 251.6), ("CO Angstrom 451.1", 451.1), ("CO Angstrom 483.5", 483.5),
       ("CO Angstrom 519.8", 519.8), ("N2+ 1st neg 391.44", 391.44), ("F I 712.79", 712.8), ("F I 739.87", 739.87),
       ("N2 1st pos (6,3) 662.36", 662.36), ("N2 1st pos (2,0) 775.37", 775.4), ("gap near 700 nm", 700.5),
       ("gap near 680-682 nm", 681.5), ("Ar II 434.81", 434.8)]
fig, axs = plt.subplots(4, 4, figsize=(17, 13))
rows_new = []
for ax, (lab, lam) in zip(axs.flat, NEW):
    for k in SPECTRA:
        wl, c = specs_all[k]
        m = (wl > lam - 8) & (wl < lam + 8)
        ax.plot(wl[m], c[m], lw=1, label=k.replace("_100ms", ""))
        i = int(np.argmin(abs(wl - lam)))
        rows_new.append(dict(target=lab, nm=lam, spectrum=k, window_mean=round(float(c[i - 3:i + 4].mean()), 1),
                             max_within_8nm=round(float(c[m].max()), 1)))
    ax.axvline(lam, color="k", ls=":", lw=0.8)
    ax.set_title(lab, fontsize=9)
axs.flat[0].legend(fontsize=6)
fig.suptitle("D2. Candidate positions for spare rows, on last quarter's spectra (raw counts, 100 ms). Dotted line = "
             "reference wavelength (NIST or band head), not corrected for the instrument offset.", fontsize=10)
fig.tight_layout(rect=[0, 0, 1, 0.96])
fig.savefig(FD + "/D2_candidate_positions_on_archive_spectra.png", dpi=120)
pd.DataFrame(rows_new).to_csv(TD + "/D_candidate_positions_archive.csv", index=False)
