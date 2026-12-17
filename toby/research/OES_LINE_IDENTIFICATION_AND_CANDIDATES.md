# OES line identification and endpoint candidates (Session 1 data, written 2026-12-02)

Scope: what each of the 12 OES rows actually sees on this spectrometer, which rows to use from Session 2 on, and which signal from Session 1 would make the best endpoint detector **if** the 188-226 s event was the oxide clear. That "if" is not established (audit C, claim 8: PLAUSIBLE only).

Analysis files: `analysis/2026-12-02_session1/scripts_D/` (D_01 line ID, D_02 detectors, D_03 threshold sweep), `tables_D/` (all numbers below; NIST downloads in `tables_D/nist_raw/`), `figures_D/` (D1 to D5). Inputs: the Session 1 0.5 s Trend export (`tables/A_oes_trend_0p5s.csv`) and four of last quarter's saved spectra from the archive, **read only** (`Wafer_1_data/Mid Backside Run.csv`; `Lab 3/.../Wafer 2/Wafer2_after_start.csv`, `wafer2_front_10min.csv`, `Wafer2_end.csv`). The archive spectra come from the same spectrometer on the same pixel grid: the pixels in photo 20 (817, 1984, 942) give 387.16, 706.89 and 419.99 nm on the archive wavelength axis, which matches the stored values.

Tags: [measured] = computed from the data here; [NIST] = NIST ASD record downloaded today; [fetched] = primary text downloaded and read; [snippet] = search-result excerpt only; [recall] = from memory, not checked; [inferred] = my reasoning.

---

## One-screen summary

**The instrument.** Pixel spacing is 0.25 nm at 300 nm and 0.29 nm at 750 nm. A single line comes out about **2.4 nm wide** at half height (range 2.0 to 3.2 nm over 32 fits). So the 7-pixel window, which spans 1.8 to 2.0 nm, is narrower than one line. In the red, lines appear about **0.4 nm below** their NIST wavelengths. The shift below 600 nm is not measured. Lines closer than about 2.5 nm cannot be separated, and a narrower window would not help. [measured]

**Typed against stored.** Seven of the ten wavelengths you were told to type are stored **exactly one pixel (0.25 to 0.29 nm) away**. Four moved up and three moved down. All ten instructed values sit within 0.1 to 0.3 pixel of a pixel centre, so "the software snapped to the nearest pixel" (the notebook's explanation) **cannot produce this result**. The files cannot tell a software quirk apart from different keystrokes. On last quarter's spectra the shift changes a window's reading by -10 % to +5 %. That does not matter within one run. Keep the stored values; do not "fix" them. Details in section 2.

**What the windows really see** (identity by position plus last quarter's spectra; no Session 1 spectrum was saved):

| Row (name stays) | Stored nm | Most likely identity | Confidence |
|---|---|---|---|
| 1 Ar 1 reference | 750.6 | Ar I 750.39 + Ar I 751.47 blend, plus an N2 first-positive band underneath when nitrogen is high | high for Ar; background size medium |
| 2 F-2 | 685.3 | F I 685.60 sitting on N2 first-positive bands (10,8) 685.9 and (3,0) 687.5 | medium |
| 3 OH-related | 336.9 | N2 second positive (0,0) 337.1. **Not OH** | high |
| 4 F 1 emission | 703.4 | F I 703.75 (the classic actinometry line) on an N2 first-positive background | medium |
| 5 H-alpha | 656.5 | H I 656.28 when H is present (the archive peak sits at 656.5 on this instrument); N2 first-positive bands otherwise | medium |
| 7 CO-related1 | 297.7 | N2 second positive (2,0) 297.68, with CO third positive (0,1) 297.7 at the same place. **Not a clean CO channel** | high that N2 is present; CO share unknown |
| 8 SiF candidate | 439.4 | **No resolvable line.** Shoulder of the 434 nm N2 band and continuum. SiF A-X (436.8 / 440 nm) is not seen in any archive spectrum | high that it is background |
| 10 CH-related | 387.2 | CN violet (0,0) 388.3 / (1,1) 387.1, N2 second positive (3,6) 389.5 and N2+ (1,1) 388.4, unresolved. **Not CH** (431 nm) | high for "CN + N2 blend"; split unknown |
| 11 Ar | 706.9 | Ar I 706.72 plus the N2 first-positive (8,6) band near 706 | medium-high |
| 12 Ar/Siox | 420.0 | Ar I 419.83 + 420.07, plus N2 second positive (2,6) 420.05 and N2+ (2,3) 419.9 when N2 is high | high for Ar |
| 6, 9 | 179.8 | Unused (no light) | — |

**Top endpoint candidates** (one run, in-sample, assuming the event is the clear):

1. **Sum ratio (703.4 + 685.3) / (706.9 + 750.6), or 703.4/750.6.** Step -24 to -26 % against about 0.2 % noise (5 s mean). Within about ±2 % from 15 s to 185 s (+3 % at 10 s). A rule "5 s trailing mean drops below the trailing 60 s trend by 5 noise units" fires at **195 to 196 s**, 7 to 8 s after the ramp starts. It does not fire anywhere in the windows tested (75 to 185 s and 300 to 828 s). **Weakness:** after the event these ratios keep drifting down 2.7 to 4.5 %/min. A fixed level would be reached by drift alone within about 5 to 11 minutes, so a fixed-threshold rule fails if the clear comes late.
2. **387.2/336.9 (a "CN over N2" ratio).** Step +54 % (+55 % by ramp fit). It is the only signal that is flat after the event (+0.2 %/min, against the +54 % step). It needs arming at 60 s or later, because it starts the run 34 % high and takes 60 s to settle. A single raw sample above 1.24 × the pre-event level fires at 214 s, with no crossing from 60 to 185 s and no fall-back afterwards. That makes it the best fit for PLASMICON's plain Wait For. **Weakness:** it exists only because the chamber has nitrogen (air leak or residual air). Fixing the leak could make it vanish. Nothing in the literature documents it at an oxide clear.

(All percentages in this report are ordinary percent. The tables in `tables_D` give both: columns ending `_linear_pct` are ordinary percent; `step_pct` and the slope columns are 100 × ln, "log-percent", which is close to ordinary percent only for small changes.)
3. **703.4/706.9** (classic F/Ar actinometry pair): the same behaviour as 1, a little noisier.

**Uninformative or misassigned:** 297.7 (no change at the event: -0.4 %; N2-dominated), 750.6 alone, 706.9 alone, 420.0 alone (argon), 336.9 alone (drifts 7 to 9 %/min), and 439.4 (no SiF line; it moves like the nitrogen channels).

**Changes for Session 2** (audit C 5.5 still holds: the ten wavelengths stay):

- Row 6 "H-beta": 179.8 → **700.5** nm. This is a background point between Ar 696.5 and F 703.7. It tests how much of the "F" windows is band background.
- Row 9 "CO-related2": 179.8 → **451.0** nm. A candidate for the CO Angstrom (0,0) band, identified by position only. CO is the oxide product that an endpoint patent says falls at the clear.
- Cost: the dark row that audit C used as an instrument check is lost.
- **Not** 777 nm (atomic oxygen) or 288 nm (atomic silicon), which C suggested. Last quarter's spectra show 777 sits on the wing of the strong Ar 772.4 line, and 288 shows no silicon line.
- Session 2 stops at 2:00, so the event will not happen. Use it as an **identity and start-up test**: a Scope View photo at about 60 s, and snapshots only if the snapshot test is clean.

**Open questions:** Was the event the clear? (Session 2 thickness test.) How much of the 703.4 and 685.3 windows is F, against N2 band? (Row 6, plus a spectrum.) Is 387/337 repeatable between runs as an absolute level? (Needs 2 or more runs.) Can PLASMICON Wait For use a ratio of two custom-named channels? (Untested.) Why did 7 of 10 typed values move one pixel? (Pumps-off test, section 2.)

---

## 1. The spectrometer, measured from last quarter's spectra

| Quantity | Value | How |
|---|---|---|
| Pixels, range | 3,648 pixels, 179.80 to 1208.42 nm | archive snapshot wavelength axis [measured] |
| Pixel spacing | 0.25 nm (300 nm), 0.26 (400), 0.27 (500), 0.28 (600), 0.29 (700), 0.285 (750) | same [measured] |
| Line width (FWHM) | **2.4 nm median**; 2.0 to 2.7 nm for clean red Ar lines; 3.2 nm at 404 nm (probably a blend) | Gaussian fits to 11 isolated Ar I lines in 4 spectra, 32 fits with S/N > 15 (`D_instrument_lines.csv`) [measured] |
| 7-pixel window width | 1.75 nm (UV) to 2.0 nm (red) | 7 × spacing [measured] |
| Wavelength error in the red | Lines appear **0.41 nm low** (median of 650 to 780 nm lines; -0.10 to -0.55 by line); 0 to -0.3 nm from 795 to 912 nm | fitted centre minus NIST [measured] |
| Wavelength error below 600 nm | Not measured. One line (Ar I 404.44) gave +0.36 nm but is probably blended with the N2 405.9 band. Treat as ±0.4 nm. | [measured, inconclusive] |
| Where target features appear on this instrument | Ar 750 blend: 750.31 to 750.38. Ar 706.72: 706.5 to 706.6. F 703.75: 703.2 (one weak fit). H-alpha: 656.48 to 656.50. N2 337: 336.9 to 337.1. 297.7 band: 296.8 to 297.0. 387 to 388 blob: 387.75. Ar 420 blend: 419.6 to 420.0 | `D_archive_peak_positions.csv` [measured] |

What this means in plain words:

- This is a low-resolution survey spectrometer, as expected for the ASEQ LR1/LR2 family (the 3,648-pixel count is typical of that family [recall]).
- The 7-pixel window is already narrower than a line, so **narrowing the window cannot separate F 703.7 from the band under it**. It would only add noise.
- Separating them needs either a reference point beside the line (row 6, section 4) or a saved spectrum to fit.
- Typed wavelengths are on the **instrument's scale**, not NIST's. The plan's values (750.3, 703.4, 685.6 and so on) were taken from last quarter's peak positions, which was the right approach.

## 2. Typed against stored values (discrepancy check)

You say you changed only wavelengths, as instructed, and not the names. The names are confirmed unchanged: photo 22 and the CSV headers carry the 12 original names. For the wavelengths, see `D_typed_vs_stored.csv` [measured].

| Row | Instructed | Stored | Instructed value in pixels | Pixel moved | nm moved | Effect on reading, last quarter's spectra |
|---|---|---|---|---|---|---|
| 1 Ar 1 reference | 750.3 | 750.6 | 2135.07 | +1 | +0.29 | -1.0 to +1.7 % |
| 2 F-2 | 685.6 | 685.3 | 1908.93 | -1 | -0.28 | -0.1 to -9.9 % (moves away from the N2 band at 687; arguably better for F) |
| 3 OH-related | 336.9 | 336.9 | 623.08 | 0 | 0 | 0 |
| 4 F 1 emission | 703.4 | 703.4 | 1971.86 | 0 | 0 | 0 |
| 5 H-alpha | 656.3 | 656.5 | 1804.32 | +1 | +0.28 | -0.9 to +2.5 % (656.5 is the measured H-alpha peak position, so the stored value is better) |
| 7 CO-related1 | 297.5 | 297.7 | 469.12 | +1 | +0.25 | -7.1 to +5.3 % |
| 8 SiF candidate | 439.6 | 439.4 | 1015.93 | -1 | -0.27 | +0.5 to +1.0 % |
| 10 CH-related | 387.4 | 387.2 | 817.92 | -1 | -0.26 | 0 to -1.0 % |
| 11 Ar | 706.6 | 706.9 | 1983.00 | +1 | +0.29 | -3.4 to +0.4 % |
| 12 Ar/Siox | 420.0 | 420.0 | 942.04 | 0 | 0 | 0 |

- **Discrepancy:** 7 of 10 stored values are one pixel off the instructed value, in both directions. Nearest-pixel rounding would have kept all ten, because every instructed value lies within 0.08 to 0.32 pixel of a pixel centre. Rounding down or up does not reproduce the pattern either. So the notebook's line "the software snapped each typed value to the nearest pixel" (`lab_sessions/2026-12-02.md`, section 3) is **not supported**. The cause is unknown: a software quirk, a different keystroke, or a spin-box click. [measured; cause unknown]
- **Does it matter?** Not for Session 1's results. All endpoint signals are within-run changes and ratios. A one-pixel shift on a 2.4 nm-wide line changes the level by a few percent and the shape of a change hardly at all. It does matter for comparing levels between sessions, so **keep the stored values** from now on (audit C 5.5) and write the stored value, not the typed one, in each session's map.
- **Pumps-off test before Session 2 (5 min, Edit > Channel Log Setup).** On row 6 only ("H-beta", currently unused):
  1. Type 750.3, press Tab, and read the Wavelength and Pixel boxes. Expected pixel: 2135.
  2. Type 700.5 and read again. Expected pixel: 1962 (700.56 nm).
  3. Photograph the dialog with the Pixel column visible.
  4. Then OK.
  - If the boxes do not update until OK: press OK after each value, reopen Edit > Channel Log Setup, and read the stored value and pixel then.
  - This shows whether the software moves a value by one pixel when you type it. From then on the rule is: **type, read back, and accept if the stored value is within ±0.3 nm of the target.**

## 3. Line-identification table

How to read it:

- "Capture" = the fraction of a line's peak height the 7-pixel window returns, after shifting the line by the instrument offset (red only) and blurring it to 2.4 nm (`D_line_candidates.csv`). For bands, a crude flat 4 nm tail is assumed, so band captures are rough.
- NIST relative intensities can only be compared within one species, not between elements [NIST ASD help, recall].
- Upper-level energies are E_k from NIST.
- Ions with upper levels of 20 to 35 eV (N II, O II, C II, Si II, F II) appear in the full table but are **not credible** contributors in a 100 W, about 8 mTorr CF4/Ar plasma [inferred].
- "Line fraction" = how far the window sits above a straight base drawn between the lowest points 1.6 to 4.5 nm on each side, in last quarter's spectra (`D_window_line_vs_base.csv`). It is crude: in band regions the "base" is itself band.
- Archive spectra: Sept 14 (dim, almost no nitrogen) and Lab 3 (nitrogen-rich; 336.9 nm was 5 times Ar 750 just after start, 0.9 times at the end).
- Session 1 sat between them: 336.9/750.6 = 1.1 at 60 s, 0.39 at RF off (audit C).

### 3.1 Row by row

**Row 1 "Ar 1 reference", stored 750.6 (instructed 750.3)**

- Candidates:
  - Ar I 750.387 (NIST rel. 20,000; upper level 13.480 eV, 2p1; capture 0.77).
  - Ar I 751.465 (15,000; 13.273 eV; capture 0.80).
  - N2 first positive (4,2) head 750.47 nm [fetched, Lofthus and Krupenie Table 28].
  - F I 751.49 (rel. 900; weak, but it is under the window).
  - [NIST]
- On this instrument the two Ar lines merge into one peak at 750.3 to 750.4. The stored window sits 0.25 nm to the red of that peak and loses 1 to 2 %.
- In the nitrogen-rich Lab 3 spectrum the window is 61 % line and **39 % base**. In the dim Sept 14 spectrum it is almost all line. So in a nitrogen-rich plasma "Ar 750" carries a nitrogen component. [measured]
- Most likely: Ar I 750.39 + 751.47, plus some N2 first-positive band. Confidence: high for Ar.
- Role: Coburn and Chen's actinometer for F 703.7. They paired F 703.7 (upper level 14.75 eV) with Ar 750.4 (13.48 eV) [snippet of IUPAC review citing Coburn and Chen 1980].
- Expected at the clear: no change if it is a true reference. Session 1: +3.5 % (30 s means); the slope changed from +6.1 to +1.5 %/min (audit C).

**Row 2 "F-2", stored 685.3 (instructed 685.6)**

- Candidates:
  - F I 685.603 (rel. 50,000, the strongest F I line in the red; upper level 14.505 eV, 3p 4D°; capture 0.88).
  - F I 687.022 (8,000; 14.555 eV; capture 0.54).
  - F I 683.426 (9,000; 14.544 eV).
  - Ar I 687.129 (rel. 150, weak).
  - N2 first positive (10,8) 685.93 and (3,0) 687.52 band heads [fetched, Table 28].
  - [NIST]
- Last quarter's spectra disagree with each other here [measured]:
  - In the Lab 3 10 min and end spectra the 684 to 688 nm region peaks at **686.8 to 686.9 nm**. That matches the N2 (3,0) band, not F 685.6 (which would appear at about 685.2).
  - In the nitrogen-rich start spectrum a broad peak fits at **685.72 nm** (2.97 nm wide, S/N 25). That is a blend, possibly F 685.6 with the N2 (10,8) head at 685.9.
- So the F share of this window changed during that run.
- Window line fraction: 0.37 in all three Lab 3 spectra. [measured]
- Most likely: F I 685.60 on a large N2 first-positive background. Confidence: medium.
- Expected at the clear: F falls or stays flat in plain CF4 once silicon is exposed. Silicon is the bigger fluorine sink (loading effect: Mogab 1977, lit update S13 [snippet]; direction "medium" confidence, lit update section 1). Session 1: -20 % (30 s means).

**Row 3 "OH-related", stored 336.9**

- Candidates:
  - N2 second positive (0,0) head 337.13 nm (Table 29; the strongest band of the system in Pearse and Gaydon's estimate quoted there [fetched]).
  - NH A-X (0,0) 336.0 nm [recall].
  - Ar II 337.64 (NIST rel. 155, upper level 24.8 eV, not credible).
- The archive peak sits at 336.9 to 337.1, so the window is on the band head. OH A-X is at about 306 to 309 nm [recall], **not here**.
- In the Lab 3 end spectrum the window is mostly a broad UV background (line fraction 0.16). That background is possibly CF2 A-X emission [recall, unverified].
- Most likely: N2 second positive (0,0). Confidence: high.
- Expected at the clear: no direct link to the wafer. Session 1: +8 %, then -44 % over the run (nitrogen being used up or pumped out).

**Row 4 "F 1 emission", stored 703.4**

- Candidates:
  - F I 703.747 (rel. 45,000; upper level 14.746 eV, 3p 2P°; capture 0.88).
  - Ar I 703.025 (rel. 150, weak).
  - Si I 703.49 (rel. 250; needs Si atoms; none were seen at 288 or 251 nm).
  - N2 first positive (8,6) head 705.95, whose violet-degraded tail runs under the window [fetched, Table 28].
  - Ar I 706.72 is 3.3 nm away (capture 0.06).
  - [NIST]
- A small bump at about 703.2 to 703.4 is visible by eye in the three Lab 3 spectra (figure D1). Only one Gaussian fit succeeded: 703.17 nm, S/N 7, in the nitrogen-rich start spectrum. In the other two the fit slid to the 705.7 band. In the dim Sept 14 spectrum the region is at noise level.
- So F 703.75 most likely appears near 703.2 to 703.4, consistent with the 0.4 nm red offset, and the window is centred on it. This is weakly established.
- In nitrogen-rich Lab 3 the window was only **6 to 21 % above its local base**: F 703.7 is a small bump on band background there. [measured]
- **A lower bound for Session 1** [inferred, ordinary percent, 30 s means]:
  - The window fell 23 % at the event while the nitrogen band at 336.9 rose 8 %.
  - If the band part of the window followed 336.9 and the rest changed by X, then f·X + (1−f)·8 % = −23 %.
  - Even if the rest vanished completely (X = −100 %), the non-band share is **f ≥ 0.29** (f ≥ 0.23 if the band part stayed flat). If it halved, f = 0.54.
  - So at least about a quarter of the 703.4 window in Session 1 was something other than nitrogen band, and that part fell sharply. The same arithmetic for 685.3 (−20 %) gives f ≥ 0.26 (0.20 if flat).
  - This supports "F fell", but not "the window is mostly F".
- Most likely: F I 703.75 on an N2 first-positive background. Confidence: medium.
- Expected at the clear: as row 2 (fall or flat). Session 1: -23 %.

**Row 5 "H-alpha", stored 656.5 (instructed 656.3)**

- Candidates:
  - H I 656.28 (Balmer alpha, rel. 500,000 in H I; upper level 12.09 eV).
  - F I 656.97 (rel. 450, about 100 times weaker than F 685.6).
  - N2 first positive (7,4) 654.49 and (6,3) 662.36 [fetched, Table 28].
  - CO Angstrom (0,5) 662.0 [fetched, Krupenie 1966].
  - [NIST]
- In the Lab 3 10 min and end spectra a peak sits at 656.48 to 656.50. That is H-alpha, and the stored 656.5 is right on it.
- In the nitrogen-rich start spectrum there is no H peak; the window sits in a dip between the two N2 bands (line fraction about 0). [measured]
- Most likely: H I 656.28 when water or hydrogen is present, with N2 band otherwise. Confidence: medium.
- Expected at the clear: no wafer link expected for a dry oxide (H comes from water or the line) [inferred]. Session 1: -12 % at the event, then -41 % over the run, falling faster than 685 and 703 (audit C). That fits a decaying nitrogen or water background.

**Row 7 "CO-related1", stored 297.7 (instructed 297.5)**

- Candidates:
  - N2 second positive (2,0) head 297.68 nm [fetched, Table 29].
  - CO third positive b-a (0,1) at 297.7 nm [fetched, Krupenie 1966: "the 0-1 band at 2977 Å"].
  - O I 297.23 (NIST rel. 265, but an intercombination line from a level only 4.19 eV up; not a normal emission line here [inferred]).
  - Si I 297.04 (rel. 55; needs Si atoms).
- The archive feature peaks at 296.8 to 297.0, as expected for a violet-degraded band, and is strongest in the nitrogen-rich spectrum. The window is 0.7 to 0.9 nm red of the blob, on the head edge.
- Most likely: N2 second positive (2,0), with an unknown CO share. Confidence: high that N2 is present.
- Expected at the clear: CO falls when the oxide is gone (patent US4493745, for CO at 451 nm [snippet]). Session 1: **-0.4 %** (step not distinguishable).
- So this window is either not CO, or CO is a small part of it. **Misassigned as a CO channel.**

**Row 8 "SiF candidate", stored 439.4 (instructed 439.6)**

- Candidates:
  - SiF A-X (0,0) 436.8 nm [snippet: RSC Faraday Trans. 2 82, 937 (1986)].
  - SiF feature "440 nm" used in patents [snippet; lit update S21].
  - N2 second positive (3,8) 441.67, (4,9) 435.50 and (0,4) 434.36 [fetched, Table 29; the 441.67 digit is unclear in the scan].
  - Ar II 440.10 (rel. 8,710; upper level 19.2 eV).
  - C I 437.14 (needs C atoms).
- In every archive spectrum the window is on the falling shoulder of the big 434 nm feature, with **no peak at 439 to 440 nm** (line fraction 0.01 to 0.09). [measured]
- Most likely: shoulder of the 434 nm N2 band plus continuum. No SiF. Confidence: high that no resolvable line is there.
- Expected at the clear: SiF changes at an oxide-to-silicon clear are not documented in any source I could open. Session 1: +7 to +10 %, moving with the nitrogen channels (audit C).
- **Misassigned.**

**Row 10 "CH-related", stored 387.2 (instructed 387.4)**

- Candidates:
  - CN violet B-X (1,1) 387.14 and (0,0) 388.34 [snippet: Brooke et al. 2014, "heads at 3883 and 3871 Å"].
  - CN (2,2) 386.19 [recall].
  - N2 second positive (4,7) 385.79 and (3,6) 389.46 [fetched, Table 29].
  - N2+ first negative (1,1) 388.43, (2,2) 385.79 and (0,0) 391.44 [fetched, Table 42].
  - H I 388.91 (H8, rel. 70,000 within H I).
  - Another source reports CN violet overlapped by N2+ and N2 bands in this region [lit update S28, snippet].
- On this instrument it is one blob, peaking at 387.75 in the Lab 3 end spectrum and saturated in the other two. CH A-X is at 431.4 nm [recall], **not here**.
- Most likely: CN violet + N2 second positive + N2+ first negative, unresolved. Confidence: high for the blend; split unknown.
- Expected at the clear: no source documents CN at an oxide clear (lit update section 1, item 6). A rise fits "an oxygen source went away, so more free carbon", but does not say which source [inferred]. CN is used as an air-leak and nitride marker (US7456939, lit update S20 [snippet]). Session 1: +66 % (30 s means; audit C: +61 % by ramp fit).

**Row 11 "Ar", stored 706.9 (instructed 706.6)**

- Candidates:
  - Ar I 706.722 (rel. 10,000; upper level 13.302 eV, 2p3; capture 0.79).
  - Ar I 706.874 (rel. 100).
  - N2 first positive (8,6) 705.95 [fetched].
  - C I 707.1 to 708.8 lines (need C atoms).
- Archive peak at 706.5 to 706.6. Line fraction 0.20 (nitrogen-rich) to 0.65 (end of Lab 3).
- Most likely: Ar I 706.72 plus N2 band. Confidence: medium-high.
- Role: the F 703.7 partner. Its upper level is closer in wavelength to F 703.7 than 750.4 is, but its excitation energy is further from F's (13.30 against 14.75 eV) [NIST].
- Coburn and Chen used 750.4 [snippet]. The 2p1 level of 750.4 is fed mainly by direct excitation from the ground state, which is why it is the usual actinometer [recall].
- Expected at the clear: no change. Session 1: -0.3 % (30 s means); the 706.9/750.6 "control" ratio fell 3.6 %. That is small but not zero, so even the argon pair is touched by the event: a nitrogen-band change under one window, or a change in electron energy [inferred].

**Row 12 "Ar/Siox", stored 420.0**

- Candidates:
  - Ar I 420.067 (rel. 400; 14.499 eV) and 419.832 (rel. 200; 14.576 eV).
  - N2 second positive (2,6) 420.05 [fetched, Table 29; label from column order].
  - N2+ first negative (2,3) 419.91 [fetched, Table 42].
- Archive peak at 419.6 to 420.0.
- Most likely: Ar I 419.8 + 420.1, plus N2 bands when nitrogen is high. Confidence: high for Ar.
- Role: the "fringe" channel (audit C 3.4); its 5p upper levels make it an electron-energy probe [recall].
- Expected at the clear: no chemical change. Session 1: -1.5 %; it stopped rising at the event.

### 3.1b Other species in the brief, checked or not

| Species / band | Position | Effect on the current windows | Status |
|---|---|---|---|
| O I 777.19 / 777.42 / 777.54 | NIST, upper level 10.74 eV | None (no row there). On this instrument it sits on the wing of Ar I 772.4 and the N2 (2,0) 775.4 band; no O peak in any archive spectrum (figure D2) | [NIST], [measured] |
| O I 844.6 | NIST | None. Sits on the wing of Ar I 842.5 (figure D2) | [NIST], [measured] |
| CO Angstrom 451.1 / 483.5 / 519.8 / 561.0 | Krupenie 1966 | Not in any current window. Features at 451 and 519/520 are present in the Lab 3 spectra (figure D2); proposed for row 9 | [fetched]; identity by position |
| CO+ comet tail A-X | 308 to 720 nm range (Krupenie 1966 text) | Could add weak bands anywhere in the visible; no band positions checked | **not verified** |
| SiF2, CF, CF2, SiO bands | UV, mostly below about 350 nm | CF2 may be the broad UV background under 297.7 and 336.9 in the Lab 3 end spectrum | **recall only; not verified** |
| C2 Swan 516.5; CH 431.4; OH 306 to 309; NH 336.0 | — | Only NH is near a window (336.9), and N2 (0,0) dominates there in the archive | **recall only** |
| Si I 288.16, 251.6 group | NIST | No feature in any archive spectrum (figure D2) | [NIST], [measured] |

### 3.2 The fluorine and argon lines for actinometry (NIST check)

| Line | NIST air nm | Rel. int. | Upper level, E_k | Transition |
|---|---|---|---|---|
| F I | 703.7469 | 45,000 | 118,936.80 cm⁻¹ = **14.746 eV** | 2p⁴(³P)3s ²P (J=3/2) – 3p ²P° (3/2) |
| F I | 685.6030 | 50,000 | 116,987.39 = **14.505 eV** | 3s ⁴P (5/2) – 3p ⁴D° (7/2) |
| F I | 739.8688 | 10,000 | 115,917.91 = **14.372 eV** | 3s ⁴P (5/2) – 3p ⁴P° (5/2) |
| F I | 683.4264 | 9,000 | 117,308.56 = **14.544 eV** | 3s ⁴P (3/2) – 3p ⁴D° (3/2) |
| F I | 712.7890 | 30,000 | 14.764 eV | 3s ²P (1/2) – 3p ²P° (1/2) |
| F I | 720.2360 | 15,000 | 14.746 eV (same upper level as 703.7) | 3s ²P (1/2) – 3p ²P° (3/2) |
| Ar I | 750.3869 | 20,000 | 108,722.62 = **13.480 eV** (2p1) | 4s′[1/2]° – 4p′[1/2] |
| Ar I | 751.4652 | 15,000 | 13.273 eV | 4s[3/2]° – 4p[1/2] |
| Ar I | 706.7218 | 10,000 | 13.302 eV | 4s[3/2]° – 4p′[3/2] |
| Ar I | 811.5311 | 35,000 | 13.076 eV (2p9) | 4s[3/2]° – 4p[5/2] |
| Ar I | 763.5106 | 25,000 | 13.172 eV | 4s[3/2]° – 4p[3/2] |
| Ar I | 420.0674 / 419.8317 | 400 / 200 | 14.499 / 14.576 eV | 4s[3/2]° – 5p |

All four F lines in the brief (703.75, 685.60, 739.87, 683.43) are F I lines in NIST [NIST, fetched 2026-12-02]. On this instrument the trouble with each:

- **739.87:** sits 1.5 nm from Ar I 738.40 (rel. 10,000) and on the N2 (5,3) head at 738.72. Last quarter's spectra show only the Ar 738 peak there (figure D2). Not usable.
- **683.43:** 2.2 nm from 685.60; it falls inside the same 2.4 nm-wide blob.
- **712.79:** on the N2 (7,5) 716.5 tail and 2 nm from Ar I 714.70. Figure D2 shows a band there, not a clean line.
- **703.75** (the Coburn-Chen line) remains the best F line, with 685.60 second.

## 4. Recommended channel set (names never change)

Rule kept: no renaming, adding or reordering. Wavelength and window only. Audit C 5.5 also stays: **the ten used wavelengths, the 7-pixel window and the exposure do not change until a through-clear run and the bare-silicon control are done.** Only the two unused rows change now.

### Phase A: Session 2 until the control run (paste this map into each session note)

| Row | OES Capture name (never edit) | Type | Window | What it measures |
|---|---|---|---|---|
| 1 | Ar 1 reference | 750.6 (keep) | 7 px | Ar I 750.4 + 751.5 (+ N2 band) |
| 2 | F-2 | 685.3 (keep) | 7 px | F I 685.6 on N2 first-positive background |
| 3 | OH-related | 336.9 (keep) | 7 px | N2 second positive (0,0) |
| 4 | F 1 emission | 703.4 (keep) | 7 px | F I 703.7 on N2 first-positive background |
| 5 | H-alpha | 656.5 (keep) | 7 px | H-alpha (or N2 band) |
| 6 | H-beta | **700.5 (new)** | 7 px | **Background next to the F lines**: N2 first-positive band and continuum, no strong atomic line (only weak O I 700.2 and Si I 700.4/700.6). Reads about 0 in the nitrogen-free Sept 14 spectrum. |
| 7 | CO-related1 | 297.7 (keep) | 7 px | N2 second positive (2,0) + CO third positive (0,1) |
| 8 | SiF candidate | 439.4 (keep) | 7 px | Band shoulder; no SiF seen |
| 9 | CO-related2 | **451.0 (new)** | 7 px | **CO Angstrom (0,0) band** (head 451.1 nm; the band's tail runs to shorter wavelength). A feature is present there in last quarter's spectra. Only weak Ar I 451.07 (rel. 100) overlaps. |
| 10 | CH-related | 387.2 (keep) | 7 px | CN + N2 + N2+ blend |
| 11 | Ar | 706.9 (keep) | 7 px | Ar I 706.7 (+ N2 band) |
| 12 | Ar/Siox | 420.0 (keep) | 7 px | Ar I 419.8 + 420.1 (+ N2 bands) |

Why these two:

- **700.5 nm** turns "how much of 703.4 is band?" into a measured number each run. Endpoint ratios such as (703.4 − k·700.5)/750.6 become possible offline.
- **451.0 nm** is the one oxide-product signal with a stated direction at the clear: "the CO peak at 451 nm decreases" (US4493745 [snippet]).
- Krupenie gives relative strengths 0-0 : 0-1 : 0-2 : 0-3 = 8.2 : 10 : 3.2 : 5.3 for the 451 / 483.5 / 519.8 / 561.0 nm bands [fetched]. 483.5 is a little stronger but sits next to H-beta 486.1 (strong in the Lab 3 end spectrum, figure D2) and Ar II 484.8. 451 is the cleaner choice.
- Expected pixels: 700.5 → pixel 1962 (700.56 nm); 451.0 → 1058 (450.97 nm). Type, read back, and accept ±0.3 nm.

Why not audit C's options:

- **777.2 nm (O I):** last quarter's spectra show no O I peak, only the wing of Ar I 772.4 (figure D2).
- **288.2 nm (Si I):** shows only a smooth rising UV background. Si I 251.6 shows nothing above noise.
- A future O2-ash run could use 777, preferably typed at the long-wavelength side (about 777.6 to 777.9) and checked on a spectrum first.

Cost:

- The 179.8 nm rows were audit C's dark check for additive artifacts.
- If you would rather keep one dark row, keep row 9 at 179.8 and change only row 6. Then the CO test waits for Phase B.
- Before ignition every row still reads dark, so a background check remains possible then.

### Phase B: after the through-clear run and the control (proposal; needs a decision then)

- Row 7 "CO-related1": 297.7 → **811.2** (Ar I 811.53 appears at 811.1 to 811.3).
  - It is the cleanest argon line in the nitrogen-rich spectra: peak about 5,800 on a base of about 400 (figure D2).
  - Use it as an optical-path reference, not as an actinometer, because its 2p9 level is partly fed through metastables [recall].
  - 297.7 gave nothing at the event.
- Row 8 "SiF candidate": 439.4 → **483.0** (CO Angstrom (0,1), the strongest CO band). Alternative 519.5 for CO (0,2), with no atomic lines nearby in NIST.
  - Keep 439.4 only if a saved spectrum ever shows a SiF peak there.
- Everything else unchanged.

### What settles line identity (better than any channel choice)

1. **One sharp Scope View photo at about 60 s in every run.** It is safe: Session 1 showed opening Scope View does not disturb the log. **Crop out the login sticker before sharing.** Photo 29 shows it.
2. **Saved snapshots**, once the snapshot test in `research/LOGGING_QUESTIONS_RESOLVED.md` is clean:
   - one at about 60 s;
   - in a through-clear run, one about 20 s before and one about 40 s after the predicted event.
   - These settle the identities and whether the wavelength scale shifted (audit C 3.2).
3. **Zoomed Scope View photos** of 680 to 710 nm and 380 to 395 nm (use the zoom tool, do not change settings). They show directly whether F 703.7 and 685.6 are peaks or just slopes.

## 5. Endpoint candidates from Session 1 (assuming the 188-226 s event is the clear)

Method (`scripts_D/D_02`, `D_03`; tables `D_endpoint_metrics.csv`, `D_detector_*.csv`, `D_plasmicon_raw_threshold.csv`, `D_trend_rule_threshold_sweep.csv`):

- Data: 0.5 s Trend export only; the CSV and DATALOG are copies of the same stream (audit C claim 2).
- All series are worked on as 100·ln(signal). Steps below are converted back to **ordinary percent**. Noise and slopes are log-percent, which for changes this small equals ordinary percent to within a few tenths.
- Step: mean of 226 to 256 s against mean of 158 to 188 s. The ramp-fit step is also given.
- "Half the step" thresholds are geometric midpoints, for example × 1.24 for a +54 % step and × 0.88 for a −23 % step.
- Noise: standard deviation of the residual after a quadratic over 128 to 185 s, for single 0.5 s points and for the causal 5 s trailing mean. Lag-1 autocorrelation of the 0.5 s residual runs -0.2 to +0.6, so independent-sample formulas would be optimistic.
- All detector statistics are **causal**: trailing windows only, as a live rule would see them.
- Detector A (level): 5 s trailing mean against a reference taken 10 s before arming; fires at 50 % of the step.
- Detector B (trend deviation): 5 s trailing mean against a straight line fitted to the previous 70 to 10 s, in noise units (doubled for autocorrelation).
  - "Separation" = the largest value inside the event divided by the largest value in the rest of the run (75 to 185 s and 300 to 828 s). Above 1 means the event beats every other wiggle in this run.
- Detector C (PLASMICON-like): a single raw 0.5 s sample against a constant, with no smoothing and no hold, as Wait For would do.
- Also computed and not used for ranking: a one-sided CUSUM on the detector B score (k = 1). It ranks the F/Ar ratios first as well and fires 193 to 197 s. Its "separation" numbers are unstable because the CUSUM stays near zero outside the event (`D_endpoint_metrics.csv`, `cusum_*` columns).
- Not done: a weighted difference such as 703.4 − k·706.9. With only argon and band windows to subtract, the weight k cannot be fixed without a spectrum. Row 6 (700.5 nm) will make an offline background-subtracted F signal possible.
- **All thresholds come from this same run (in-sample).**

### 5.1 Ranking

| Rank | Series | Step (30 s means / ramp fit) | Noise, 5 s mean | Ramp start–end | Separation (trend rule) | Trend rule z > 5 fires | Raw-sample rule at 50 % of step | Drift after event | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| 1 | (703.4+685.3)/(706.9+750.6) | -24 % / -21 % | 0.18 % | 188–220 s | **12.8** | 195.3 s | fires 202.8 s; 0 crossings 60–185 s | -3.5 %/min (same direction as the step; drift equals the step in 7.7 min) | Best for detecting the onset |
| 2 | 703.4/750.6 | -26 % / -23 % | 0.20 % | 188–220 | 11.6 | 195.8 | 202.3 s; 0 | -2.7 %/min (11 min) | Same |
| 3 | 685.3/750.6 | -23 % / -20 % | 0.24 % | 188–222 | 9.3 | 195.8 | 202.8 s; 0 | -4.5 %/min (5.7 min) | Same, more drift |
| 4 | 703.4/706.9 (classic) | -23 % / -20 % | 0.25 % | 188–218 | 7.2 | 196.3 | 201.8 s; 0 | -2.3 %/min (11 min) | Good; the textbook pair |
| 5 | **387.2/336.9** | +54 % / +55 % | 0.27 % | 196–230 | 2.6 (start-up wiggle) | 87 s (false; start-up) | **213.8 s; 0 crossings 60–185 s; 0 fall-backs after** | **+0.2 %/min** (193 min to equal the step) | **Best drift robustness; best for a fixed Wait For level; must be armed at 60 s or later** |
| 6 | 703.4 alone | -23 % / -25 % | 0.23 % | 188–222 | 6.9 | 195.8 | 15 crossings 60–185 s (rising start-up) | -0.6 %/min | Depends on overall brightness; no |
| 7 | 387.2/420.0 | +69 % / +78 % | 0.21 % | 190–228 | 7.9 | 194.3 (z > 8) | 209.8 s; 0 | -6.9 %/min (drifts back) | Large but not stable after |
| 8 | 439.4/420.0 | +9 % / +15 % | 0.18 % | 190–204 | 6.1 | 194.3 | 13 crossings | -2.8 %/min, then reverses | Short bump, not a level change |
| 9 | 656.5/750.6 | -15 % / -11 % | 0.27 % | 196–230 | 4.0 | 199.3 | 212.8 s; 0 | -7.3 %/min | Slow, drifts |
| — | COMBO ln(387.2/336.9) − ln(703.4/706.9) | about +99 % | 0.37 % | 192–228 | 3.9 | — | 210.8 s; 0 | +2.5 %/min | No better than its parts |
| — | 706.9/750.6 (argon control) | -3.6 % | 0.22 % | 186–222 | 2.7 | — | — | -0.4 %/min | Small but real: the event touches even the argon pair |
| — | 297.7, 750.6, 706.9, 420.0, 336.9 alone; 336.9/750.6; 297.7/336.9 | -0.4 to +8 % | — | — | 0.5 to 1.8 | — | many crossings | — | **Uninformative** |

Figures: `D3_event_top_candidates.png` (event close-up with the rule thresholds), `D4_ranking.png` (separation), `D5_whole_run.png` (whole ICP step).

### 5.2 Proposed rules and expected delay

- **Offline or operator-watched rule (best onset timing).** On (703.4+685.3)/(706.9+750.6), or on 703.4/706.9:
  - Fire when the 5 s trailing mean falls more than 5 noise units below the straight line through the previous 70 to 10 s.
  - In Session 1 it fires at **195 to 196 s**: **7 to 8 s after the ramp starts** and about 25 s before it ends.
  - At z > 3 to z > 8 it fires 194 to 198 s, with no trigger in the windows tested (75 to 185 s and 300 to 828 s; the 185 to 300 s span around the event was not used as a null).
  - It needs 75 s of plasma before it can run (arming), and it ignores slow drift by design.
  - PLASMICON cannot do this: Wait For has no smoothing, trend or self-reference (audit C 5.6). It would be a script on the exported data, or the operator watching Trend View.
- **PLASMICON Wait For rule (fixed constant).** "387.2/336.9 above (pre-event level × 1.24)", armed at 60 s or later.
  - Session 1: first raw crossing at **214 s** (26 s after ramp start, 12 s before ramp end). No raw sample crossed between 60 and 185 s, and none fell back across in the 10 minutes after.
  - The equivalent F/Ar rule ("703.4/706.9 below pre-level × 0.88") fires at 202 s, also with no early crossings.
  - **The catch for both:** the constant must be known before the run, and nothing yet says the absolute level repeats between runs. Two or more runs are needed for that.
  - The ratio's slow drift makes the F/Ar version risky for a late clear. The 387/337 version tolerates drift but depends on the leak.
- **Arming.** Do not arm before 60 s:
  - 387.2/336.9 starts the run 34 % high (6 s) and settles only by about 60 s.
  - The level rule on single channels fires falsely in start-up (750.6, 297.7, 706.9, 420.0 all trigger at 60 to 75 s when armed at 60 s; table `D_detector_level_rule.csv`).
- **Drift test.** Re-arm a 50 %-of-step level rule at 300 s with a fresh reference. Drift alone then reaches the threshold at 440 to 604 s for the F/Ar ratios and 366 s for 656.5/750.6, but never for 387.2/336.9 (table `D_detector_level_rule.csv`). This is the practical meaning of "not robust to drift": if the clear had come 5 or more minutes later, a fixed F/Ar threshold could have fired on drift first.

### 5.3 Consistent and inconsistent with the literature

| Observation | Literature expectation | Verdict |
|---|---|---|
| F windows fall 20 to 23 %; F/Ar ratios fall 20 to 26 % and stay low | Plain CF4: exposed silicon consumes more F than oxide, so F falls or stays flat at clear (Mogab 1977 loading; lit update S13 [snippet] and section 1). Size not documented; rough arithmetic allows about 20 % only for a fast etch (audit C 3.6) | **Consistent in direction**; size plausible only for a fast etch |
| F/Ar chosen as 703.7/750.4 | Coburn and Chen 1980 actinometry pair, F 703.6/703.7 with Ar 750.4 [snippet via IUPAC review] | Consistent; 703.4 and 750.6 are the right windows on this instrument's scale |
| "CO" 297.7 does not fall | CO should fall when the oxide is gone (US4493745, CO 451 nm [snippet]) | **Inconsistent if the window were CO**; consistent with it being N2 second positive (2,0) |
| 387 nm (CN blend) rises 61 to 66 % | No source documents CN at an oxide clear (lit update item 6). Mechanism "less oxygen, more free carbon" is an inference | Neither; plausible, undocumented |
| 439.4 "SiF" rises 7 to 10 % briefly | No opened source gives SiF direction at an oxide-to-Si clear; patents use SiF 440 as a reference [snippet] | Uninformative; no SiF line was resolved there |
| Argon reference changes slope at the event; 706.9/750.6 shifts 3.6 % | Ideal actinometer: no change. Argon lines respond to electron-energy changes; actinometry assumptions are questioned at low power (lit update S25 [snippet]) | Mild warning: ratios to Ar are not perfectly neutral |
| USC OES SOP: oxide endpoint is a "weak trend endpoint" needing thickness calibration, using 704 and 750 nm [snippet] | — | Consistent with needing a through-clear run and thickness data before trusting any rule |

### 5.4 What one run can and cannot establish

- **Can:**
  - Session 1 had one large, sharp, multi-channel change.
  - In this run the F/Ar ratios and 387.2/336.9 separate it from everything else at the thresholds above.
  - Their relative noise is 0.2 to 0.3 % (5 s).
  - The onset can be timed to within a few seconds.
- **Cannot:**
  - That the event was the clear (audit C claim 8).
  - That it repeats.
  - Any false-alarm rate: in-sample thresholds after looking at the data, about 25 series tried, autocorrelated noise, and only about 10 minutes of "null" data in one run.
  - That 387.2/336.9 or the absolute F/Ar levels are the same next run.
  - That the "F" windows are mostly F: the event arithmetic only bounds the non-nitrogen share at about a quarter or more.
- Expect the real separation to be smaller once thresholds are fixed in advance and tested on new runs.

## 6. What the first run gives us, and what the next runs should test

**Promising:**

- The plasma contains a clean two-level signal (387.2/336.9: flat, step, flat). After the event it drifts only 0.2 %/min, against a 54 % step.
- The classic F/Ar actinometry pair also steps cleanly, with noise at 0.2 to 0.3 % of the level.
- If the event is the clear, both are good endpoint signals. Even a fixed PLASMICON level would have worked in this run when armed at 60 s.
- The windows the plan chose are on the right features for this instrument's scale; only their identities need confirming.

**To change and test:**

- Session 2 (2:00 stop; the event should not happen):
  - Phase A map, with rows 6 and 9 at 700.5 and 451.0.
  - Scope View photo at about 60 s, zoomed photos of 680 to 710 and 380 to 395 nm, and snapshots if the snapshot test passes.
  - Record the 60 to 120 s levels of 387.2/336.9, 703.4/706.9 and (703.4+685.3)/(706.9+750.6). Comparing them with Session 1 (the 158 to 188 s levels; table `D_endpoint_metrics.csv`, start-up table `D_trend_rule_threshold_sweep.csv`) is the first estimate of how well a fixed Wait For constant would carry between runs.
- Through-clear run:
  - Use the rules in 5.2 **fixed in advance**: z > 5 trend rule on the F/Ar sum ratio (offline), and 387/337 above its 60 to 120 s level × 1.24 (PLASMICON-style).
  - Report the trigger times against the clear time predicted from Session 2's rate. Add before and after snapshots.
  - Pass: triggers within 15 % of the predicted time (audit C 5.4 A).
- Bare-silicon control: none of these rules should fire. If 387/337 still steps, it is a chamber or nitrogen effect, not the wafer.
- **Leak question:** if the air leak is found and fixed, the 387/337 signal may disappear. The F/Ar and CO (451) signals would then carry the endpoint. That is the reason to start logging 451 now.

---

## References

Fetched = text downloaded and read (tool or PDF). Snippet = search-result excerpt only. Recall = memory, not verified today. "Lit update Sx" = entry in `research/LIT_REVIEW_UPDATE_2026-12-02.md`, with the access level given there.

1. **NIST Atomic Spectra Database**, version 5.x, Lines query (Kramida, Ralchenko, Reader and NIST ASD Team). Form: https://physics.nist.gov/PhysRefData/ASD/lines_form.html. Queries used today (tab-delimited, saved verbatim in `analysis/2026-12-02_session1/tables_D/nist_raw/`), for example: https://physics.nist.gov/cgi-bin/ASD/lines1.pl?spectra=F+I&limits_type=0&low_w=680&upp_w=745&unit=1&format=3&line_out=0&en_unit=0&output=0&show_obs_wl=1&show_calc_wl=1&intens_out=on&conf_out=on&term_out=on&enrg_out=on&J_out=on&submit=Retrieve+Data . Spectra: Ar I, Ar II, F I, F II, H I, N I, N II, O I, O II, C I, C II, Si I, Si II, in windows around every channel, plus 280 to 930 nm for Ar I, Ar II, N II, F I, O I, H I. **Fetched.**
2. A. Lofthus and P. H. Krupenie, "The spectrum of molecular nitrogen", J. Phys. Chem. Ref. Data 6, 113 (1977). https://srd.nist.gov/jpcrdreprint/1.555546.pdf . Table 28 (N2 B-A first positive, P1 heads), Table 29 (N2 C-B second positive), Table 42 (N2+ B-X first negative). **Fetched** (scanned PDF, OCR text). Wavelengths read from OCR; the (v′,v″) labels were matched to wavelengths by column order and are **inferred**. The 441.67 nm (3,8) value has an unclear digit.
3. P. H. Krupenie, "The Band Spectrum of Carbon Monoxide", NSRDS-NBS 5 (1966). https://nvlpubs.nist.gov/nistpubs/Legacy/NSRDS/nbsnsrds5.pdf . Third positive "0-1 band at 2977 Å"; Angstrom bands 4511, 4835, 5198, 5610, 6080, 6620 Å; relative intensities 0-0 8.2, 0-1 10, 0-2 3.2, 0-3 5.3 (Robinson and Nicholls). **Fetched** (OCR text).
4. J. S. A. Brooke, R. S. Ram, C. M. Western, G. Li, D. W. Schwenke, P. F. Bernath, "Line lists for the A-X (red) and B-X (violet) systems of CN ...", ApJS (2014), arXiv:1408.3828. https://arxiv.org/pdf/1408.3828 . CN violet heads 3883 and 3871 Å. **Snippet.**
5. SiF A²Σ⁺-X²Π (0,0) at 436.8 nm: J. Chem. Soc. Faraday Trans. 2, 82, 937 (1986). https://pubs.rsc.org/en/Content/ArticleLanding/1986/F2/F29868200937 . **Snippet.**
6. US Patent 4,637,938 (SiF excitation at 436.8 and 440.0 nm). https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4637938 ; and US 6,982,175 (SiF near 440 nm in endpoints), lit update S21. **Snippet.**
7. US Patent 4,493,745, "Optical emission spectroscopy end point detection in plasma etching" (CO at 451 nm decreases when the oxide is gone). https://patents.google.com/patent/US4493745 . **Snippet.**
8. J. W. Coburn and M. Chen, "Optical emission spectroscopy of reactive plasmas: a method for correlating emission intensities to reactive particle density", J. Appl. Phys. 51, 3134 (1980), doi:10.1063/1.328060. **Not opened.** Content (F 703.6 nm / Ar 750.4 nm in CF4:O2:Ar) from the IUPAC review, Pure Appl. Chem. 57, 1265 (1985): https://joomla.iupac.org/publications/pac/1985/pdf/5709x1265.pdf . **Snippet.**
9. USC Nanofab OES SOP. https://wiki.nanofab.usc.edu/images/e/e2/OES_SOP.pdf . Oxide in CHF3/Ar as a "weak trend endpoint", 704 and 750 nm. **Snippet** (also LITERATURE_REVIEW.md).
10. C. J. Mogab, "The loading effect in plasma etching", J. Electrochem. Soc. 124, 1262 (1977). Lit update S13. **Snippet.**
11. d'Agostino et al., "Spectroscopic diagnostics of CF4-O2 plasmas during Si and SiO2 etching processes", J. Appl. Phys. 52, 1259 (1981). https://www.osti.gov/biblio/6563638 . Lit update S12. **Abstract.**
12. US 7,456,939 (CN emission as an air-leak indicator). https://patents.google.com/patent/US7456939 . Lit update S20. **Snippet.**
13. Plasma Chem. Plasma Process. (2017), CN violet overlapped with N2+ first negative and N2 second positive, 380 to 400 nm. https://link.springer.com/10.1007/s11090-017-9867-x . Lit update S28. **Snippet.**
14. IBM, "Observations of argon emission lines used for fluorine atom actinometry in low power rf discharges". https://research.ibm.com/publications/observations-of-argon-emission-lines-used-for-fluorine-atom-actinometry-in-low-power-rf-discharges . Lit update S25. **Snippet.**
15. Audit C: `analysis/2026-12-02_session1/C_AUDIT_AND_NEXT_STEPS.md` (project file; event, ramp fits, F balance, Session 2 plan). **Read.**
16. Last quarter's spectra (`RIE_OES_SOP_Fall_Archive`, read only), same spectrometer: the instrument line width, offset and window-content numbers above. **Measured.**

Recalled, not verified today (treat as hints): CN (2,2) at 386.2 nm; NH A-X 336.0 nm; OH A-X 306 to 309 nm; CH A-X 431.4 nm; C2 Swan 516.5 nm; CF2 A-X as a broad UV emitter; Ar 2p1 (750.4) fed mainly by direct ground-state excitation and 2p9 (811.5) partly through metastables; ASEQ LR1/LR2 being 3,648-pixel instruments; violet degradation of the N2 first-positive system; O I 777 rising and carbon/hydrogen emission falling at the end of an O2 resist ash.
