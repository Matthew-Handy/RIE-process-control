"""Line/band identification on the one full spectrum (11:23:42.8, 54 s after ignition, BEFORE the clear). Output -> s3_spectrum_log.txt"""
from s3load import *
from scipy.signal import find_peaks
s = snapshot(D3 / "OES_2026-12-17_S3_Snapshotfewsecondsafterignition.csv")
wl = s.wl.values; I = s.I.values
print(f"pixels {len(s)}, {wl.min():.1f}-{wl.max():.1f} nm, step {np.median(np.diff(wl)):.3f} nm, max {I.max():.0f} counts (65535 = ceiling)")
def centroid(w0, half=1.5):
    m = (wl > w0 - half) & (wl < w0 + half); b = I[m].min(); return np.sum(wl[m] * (I[m] - b)) / np.sum(I[m] - b)
def fwhm(w0, span=3.5):
    m = (wl > w0 - span) & (wl < w0 + span); x = wl[m]; y = I[m] - np.percentile(I[m], 5); pk = y.argmax(); h = y[pk] / 2
    l = pk
    while l > 0 and y[l] > h: l -= 1
    r = pk
    while r < len(y) - 1 and y[r] > h: r += 1
    return x[r] - x[l], x[pk]
print("\n-- Calibration check with isolated strong Ar I lines (air wavelengths, NIST) --")
AR = [696.54, 706.72, 738.40, 750.39, 763.51, 794.82, 811.53, 842.46, 912.30]
offs = []
for a in AR:
    f, pk = fwhm(a); offs.append(pk - a); print(f"  Ar I {a:7.2f}: observed peak {pk:7.2f} (offset {pk - a:+.2f} nm), FWHM {f:.2f} nm, height {I[np.abs(wl - pk).argmin()]:.0f}")
print(f"  mean offset {np.mean(offs):+.2f} nm (SD {np.std(offs):.2f}); 750.4/751.5 and 810.4/811.5 pairs are not resolved")
pk, pr = find_peaks(I, prominence=250)
peaks = pd.DataFrame({"wl": wl[pk], "I": I[pk], "prom": pr["prominences"]})
REF = {
 "Ar I": [394.90, 404.44, 415.86, 419.83, 420.07, 425.94, 426.63, 427.22, 430.01, 433.36, 451.07, 549.59, 555.87, 560.67, 591.21, 603.21, 641.63, 667.73, 675.28, 687.13, 696.54, 703.03, 706.72, 714.70, 727.29, 738.40, 750.39, 751.47, 763.51, 772.38, 772.42, 794.82, 800.62, 801.48, 810.37, 811.53, 826.45, 840.82, 842.46, 852.14, 866.79, 912.30, 922.45, 965.78],
 "F I": [623.96, 634.85, 641.36, 677.40, 683.43, 685.60, 687.02, 690.25, 690.98, 703.75, 712.79, 720.24, 731.10, 733.20, 739.87, 742.57, 755.22, 757.34, 760.72, 775.47, 780.02],
 "N2 C-B (2nd pos.)": [297.7, 313.6, 315.9, 337.1, 353.7, 357.7, 371.1, 375.5, 380.5, 394.3, 399.8, 405.9, 420.1, 427.0, 434.4],
 "N2+ B-X (1st neg.)": [391.4, 427.8, 470.9],
 "CN B-X (violet)": [358.6, 359.0, 385.5, 386.2, 387.1, 388.3, 415.8, 418.1, 419.7, 421.6],
 "CO b-a (3rd pos.)": [283.3, 297.7, 313.4, 330.6, 349.3],
 "CO B-A (Angstrom)": [412.4, 439.3, 451.1, 483.5, 519.8, 561.0, 608.0, 662.0],
 "CO+ A-X (comet tail)": [379.6, 400.0, 401.9, 424.9, 427.4, 454.6, 456.6, 484.0, 507.2, 547.0],
 "SiF A-X": [436.8, 440.1, 443.0],
 "Si I": [251.6, 288.16, 390.55],
 "H I": [486.13, 656.28], "O I": [777.3, 844.6], "C I/C2": [247.86, 516.5, 473.7, 563.6],
}
print("\n-- Observed peaks (prominence >= 250 counts) and catalogue features within 1.0 nm --")
for _, p in peaks.iterrows():
    hits = [f"{sp} {x}" for sp, xs in REF.items() for x in xs if abs(x - p.wl) <= 1.0]
    print(f"  {p.wl:7.2f} nm  I={p.I:6.0f}  prom={p.prom:6.0f}  {'; '.join(hits) if hits else '(no catalogue match in list)'}")
peaks.round(2).to_csv(HERE / "s3_spectrum_peaks.csv", index=False)
print("\n-- What each of the 12 channel windows sits on (7-pixel average = about 2 nm wide) --")
for n, w in NAME2WL.items():
    w = float(w); i = np.abs(wl - w).argmin(); avg = I[i - 3:i + 4].mean()
    m = (wl > w - 4) & (wl < w + 4); loc_pk = wl[m][I[m].argmax()]; loc_min = I[m].min()
    near = peaks.iloc[(peaks.wl - w).abs().argmin()]
    hits = [f"{sp} {x}" for sp, xs in REF.items() for x in xs if abs(x - w) <= 1.5]
    print(f"  '{n}' {w:.1f} nm: window avg {avg:.0f}; local max within +-4 nm at {loc_pk:.1f} ({I[m].max():.0f}); local min {loc_min:.0f}; window/local-max {avg / I[m].max():.2f}; nearest peak {near.wl:.1f}; catalogue within 1.5 nm: {hits}")
print("\n-- Unblended F I lines elsewhere (peak height above local baseline) --")
for f in [623.96, 634.85, 641.36, 712.79, 720.24, 731.10, 780.02]:
    m = (wl > f - 2.5) & (wl < f + 2.5); print(f"  F I {f}: local max {I[m].max():.0f} at {wl[m][I[m].argmax()]:.2f}; baseline(min +-2.5) {I[m].min():.0f}")
print("\n-- N2 second-positive check: bands sharing the upper level v'=0 (337.1, 357.7, 380.5, 405.9) --")
for b in [315.9, 337.1, 357.7, 380.5, 405.9]:
    m = (wl > b - 1.5) & (wl < b + 1.0); print(f"  {b}: max {I[m].max():.0f} at {wl[m][I[m].argmax()]:.2f}")
