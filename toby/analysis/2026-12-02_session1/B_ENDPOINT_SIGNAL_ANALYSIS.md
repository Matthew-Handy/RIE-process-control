# Session 1 (2026-12-02): OES endpoint-signal analysis (agent B)

Run: recipe `S1_SiO2_10MIN_2026`, CF4 25 + "Ar" (MFC01) 5 sccm set, ICP 100 W, bias 20 W continuous, 40 mm, thermal SiO2 on Si, F20 before etch 145 to 152 nm (mean 148.6 nm).

Everything here was computed from the three raw files in `Session 1 12-2-26/` (read only, unchanged). Scripts are in `scripts_B/`, tables in `tables_B/`, figures in `figures_B/`. Agent A's timeline report (`A_TIMELINE_PROCESS_QA.md`) was used only as a cross-check; the two analyses agree on the plasma times.

Tags used below: **[measured]** = read or computed directly from the files; **[inferred]** = a conclusion that could be wrong; **[memory]** = a number recalled from standard references, not looked up today.

Start with the one-page figure: `figures_B/B00_one_page_summary.png`.

---

## 1. Executive verdict

**Is this data good enough for a proper endpoint analysis?**
As a signal record: yes. As proof of an endpoint: no, not yet.

- The record is complete and clean. The OES log covers the whole plasma, from 151 s before bias-on to after RF-off, with no gaps. Signal-to-noise is 70 to 360 per 0.5 s point on all ten used channels. A 1 s process log runs alongside. Last quarter had none of this. [measured]
- It is one run. No independent measurement says when the oxide cleared. No full spectrum was saved, so no line identity is confirmed. The F20 "0.0 nm" cannot say when the oxide went. So nothing below is validated.

**What the data show** [measured]

1. A large change in almost every channel between **188 and 226 s after ICP on (11:35:09 to 11:35:47 PC clock)**. The two fluorine-window channels fall 20 to 23 %. The 387 nm channel (CN candidate) rises 66 %. The 337 nm and 439 nm channels rise 11 %. The argon channels change by 5 % or less. This is far outside drift and noise: family-wise p < 0.005 (the floor of the test) under both null models.
2. Nothing comparable happens afterwards. In the window where a 12.7 to 20.9 nm/min etch would clear (7.1 to 11.7 min), the only features are steps of about 1 % that appear in all bright channels together, coincide with pressure dips, and mostly cancel in the F/Ar ratios. They are not distinguishable from this run's own slow wiggles (family-wise p = 0.6 to 0.9 against the block-bootstrap null).

**Best-supported reading** [inferred, internally consistent, not validated]

The 188 to 226 s event is the oxide clearing, about 3.4 minutes into the ICP step. If so, the etch rate was **about 39 to 47 nm/min** (148.6 nm divided by 188 to 226 s; this number needs no optics), about three times the 15 nm/min the plan assumed, and the wafer then saw roughly **10 minutes of over-etch into bare silicon**.

Why take it seriously: two lines of optical evidence and one of chemistry point the same way. They are not three independent proofs. The two optical rows share the thin-film model and the 420 nm channel, and the chemistry row is an interpretation.

| Evidence | What it gives | Check against something not used | How solid |
|---|---|---|---|
| Interference minima in five blue/UV channels arrive in wavelength order (longest wavelength first), as thin-film optics requires for a thinning oxide (section 5.2) | One straight thickness-versus-time line: 49 nm/min, zero oxide at 196 s | The line extrapolates back to 160 nm at ICP on (rough 95 % range 122 to 228); F20 said 148.6 nm. It reaches zero inside the event window. | Moderate. Model-free, but the selection rule was settled while looking at this run; p about 0.02 to 0.04 for the ordering, conditional on that selection. |
| Ratio of the two argon channels (420.0 / 750.6 nm) fitted with a thin-film model on data before 185 s only (section 5.3) | With the simplest drift model: 43 nm/min, starting thickness 144 nm, clear at 202 s | F20 thickness and the event time were not used | **Weak on its own.** The result depends on the drift model and the fit window (rate 32 to 63 nm/min, clear 168 to 227 s across reasonable choices, plus a second family of solutions that only the F20 thickness excludes). It is consistent with the first row; it does not confirm it. |
| Chemistry at the event (section 4) | F windows fall 20 to 23 %, the 387 nm (CN candidate) channel rises 66 %, the 439 nm (SiF candidate) channel rises 11 % | None | [inferred] Silicon consuming more fluorine than oxide would lower F, and SiF would rise. But the literature review (section 3.1) reports F rising slightly or changing little at oxide clear, and the 297.7 nm "CO" window did not fall. The direction is plausible, not established. |

**What is not established**

- That the event is the oxide clear. A chamber or matching-network event at the same moment cannot be ruled out with one run. One interrupted run and a bare-silicon control would settle it (section 11).
- Any line identity. In particular the "F" windows may sit on a molecular background.
- That the result repeats. Rate, nitrogen level and ratio levels are from one run on one day.
- That the wafer is clear to zero. The F20 reading means "less than roughly 10 to 15 nm", and it cannot tell an early clear from a late one (section 8.2).

**Best candidate signal:** the wavelength-matched ratio 703.4 / 706.9 nm (stale names "F 1 emission" / "Ar"), or 685.3 / 750.6 nm. Both drop about 21 % over 188 to 222 s. The 387.2 / 336.9 nm ratio gives a larger and flatter step (+54 %) but depends on nitrogen that should not be in the chamber, so do not build on it.

**One falsifiable prediction for Session 2:** stop a fresh wafer from the same box after **120 s** of ICP plasma. If the reading above is right, the F20 will find about **60 nm** left (45 to 75 nm allowing ±15 % on rate). If the old rates are right, it will find 107 to 127 nm.

---

## 2. Corrections to the working assumptions

These came out of the files and change how the run should be described. [measured]

| Assumed | Found |
|---|---|
| OES scan (re)started about 11:34, two minutes after ignition | The scan and disk log ran without a break from **11:26:44.5 to 11:48:07.5**. Ignition and the first minutes are fully recorded. |
| OES log interval 1 s | The disk CSV has one row every **1.5 s**. It is exactly every third point of the Trend View export, which has one point every **0.5 s**. The Trend export is the best record and is used throughout. |
| Three OES records | They are one data stream. The PLASMICON data-log OES columns are a sample-and-hold copy of the same points. They are not replicates and were never treated as such. |
| Scan setup 500 ms × 10 scans | Not possible: that would give one point every 5 s. Each point is one scan cycle of at most 0.5 s. Exposure is not recorded in any file. |
| Step 15 probably 13:50 | ICP on **11:32:01.5**, RF off **11:45:51**: **829.8 s = 13.83 min**. Before that, **165 s of bias-only plasma** (20 W, 1 to 7 mTorr while GV1 was being set). |
| 10 mTorr, PID on | Pressure was 6.7 to 9.5 mTorr (mean 8.3) and never reached the set point. The PID raised CF4 from 25.3 to 30.5 sccm and MFC01 from 5.6 to 6.7 sccm (+20 % each) over the step. The CF4/MFC01 flow ratio changed by only +1.1 %. |
| Clear expected at 9.9 min or later | No endpoint-like feature there. The candidate is at 3.1 to 3.8 min. |

Lower bound that needs no interpretation: if the wafer was clear at RF off, the mean rate was at least 148.6 / 13.83 = **10.75 nm/min** (11.0 at the 152 nm points).

---

## 3. Channel characterization (task 1)

Table: `tables_B/channel_characterization.csv`. Figure: `figures_B/B01_all_channels_normalized.png`.

Names in the files are stale. The second column is what each row really measured. Labels in the third column are assignments by position, not confirmed.

| Stale name | Real wavelength (nm) | Working label | Bias-only level | Level 0.5 to 3 min | Level 4 min to end | Noise per point | SNR per point | Drift 4 min to end | Change at event | Peak / saturation margin |
|---|---|---|---|---|---|---|---|---|---|---|
| Ar 1 reference | 750.6 | Ar | 1,000 | 18,440 | 23,000 | 64 | 360 | +22 % | +4 % (on a rising slope) | 25,150 / 2.6× |
| Ar | 706.9 | Ar | 200 | 3,230 | 3,790 | 32 | 117 | +18 % | +0.5 % | 4,120 / 16× |
| Ar/Siox | 420.0 | Ar (blue), may include a nitrogen band | 1,190 | 23,650 | 24,600 | 68 | 359 | +4.5 % | −0.3 % | 39,070 at ignition / 1.7× |
| F 1 emission | 703.4 | F window (near the Ar 706.9 wing) | 54 | 2,590 | 2,050 | 27 | 75 | −6 % | **−23 %** | 2,860 / 23× |
| F-2 | 685.3 | F window | 72 | 2,650 | 1,990 | 29 | 68 | −22 % | **−20 %** | 2,920 / 22× |
| H-alpha | 656.5 | H or molecular background | 68 | 3,090 | 2,190 | 26 | 83 | −41 % | −12 % | 5,240 / 13× |
| SiF candidate | 439.4 | SiF, Ar ion or nitrogen band (undecided) | 109 | 6,280 | 6,060 | 40 | 153 | −20 % | +8 to +11 % | 15,660 at ignition / 4.2× |
| CH-related | 387.2 | CN band candidate (needs N and C) | 70 | 9,040 | 11,100 | 55 | 201 | −47 % | **+66 %** | 14,760 / 4.4× |
| OH-related | 336.9 | N2 band candidate | 387 | 17,080 | 13,200 | 47 | 282 | −49 % | +9 to +11 % | 19,240 / 3.4× |
| CO-related1 | 297.7 | CO or another band (undecided) | 27 | 2,300 | 1,920 | 28 | 70 | −23 % | +1 % | 3,150 / 21× |
| H-beta, CO-related2 | 179.8 | unused | 10 | 30 | 28 | 13 | 2 | none | none | no light |

Counts are 7-pixel window averages, dark and background subtracted. "Noise per point" is the point-to-point scatter after 4 min. "Change at event" compares 30 s before with 30 s after.

Points to note:

- **All ten used channels are usable.** The weakest (the F windows, 297.7, 656.5) still have SNR near 70 per 0.5 s point, about 300 per 10 s average. This is far better than last quarter, when the same windows sat at noise level.
- **Do not raise the exposure.** The 420.0 nm window reached 39,070 counts at ignition. The brightest single pixel is higher than the window average, so the real margin at ignition is perhaps 1.4×. Steady-state margin is 2.6×.
- **Noise is light-limited.** Dark noise is 13 to 15 counts per point on every channel. Under plasma the extra variance scales with the signal (0.15 to 0.3 counts² per count), as shot noise does.
- **Slow wiggles on the bright channels are not noise.** After removing a smooth (cubic) drift, the 750.6, 420.0, 439.4, 387.2 and 336.9 nm residuals are correlated over 7 to 17 s (lag-1 autocorrelation 0.2 to 0.5). Their effective sample size is **35 to 80 out of 1,174 points**. The dim channels are white (effective size equals the count). Any naive p-value on a bright channel would be overstated by a large factor. See section 6.
- **The two unused rows** rise from 10 to 30 counts when the plasma is on. That is stray light, a useful measure of the floor.

### Do the rows measure what the labels say?

Only partly checkable. The only spectrum is the 11:34 photo (`data/2026-12-02_session1/photos/29_oescapture_scope_spectrum_1134.jpg`), read by eye.

- Strong lines near 750, 763 and 811 nm and near 420 to 427 nm are where argon lines are expected. [inferred from position]
- Two tall peaks near 337 and 357 nm and a forest from 370 to 440 nm are where the nitrogen second-positive bands and CN are expected. [inferred from position] The 336.9 nm channel reads 10,000 to 19,000 counts, comparable to argon 750.
- Compared with the archive spectra at the same window positions (`tables_B/channel_levels_vs_archive_spectra.csv`): 336.9/750.6 was 0.14 on 2026-09-14, 5.2 at the start of the nitrogen-rich Lab 3 run, and **0.81 falling to 0.39 today**. So today's plasma carried much more of whatever emits at 337 nm than the September baseline, and it decayed by half during the run. [measured] If that is nitrogen, its source is unknown: vent gas left on the walls, a leak, or gas left in a line. Agent A's process data should be read with this in mind.
- **420.0 nm is not a clean argon line today.** After 4 min it is reproduced to 0.4 % by 0.87 × (750.6) + 0.34 × (336.9), which would put about 18 % of the window on the 337-related emitter. The same two-component fit fails before the event (coefficients change), so this is indicative only. [measured fit, inferred meaning]
- **The F windows may sit on a background.** Between 450 and 700 nm the photo shows a continuous "grass" of a few thousand counts, similar to the 2,000 to 3,000 counts in the 685.3, 703.4 and 656.5 nm windows. Relative to argon 750 these windows are 3 to 5 times brighter than on 2026-09-14. If part of each window is background, the true fluorine drop at the event is larger than 20 %. The drop itself is not a nitrogen effect: the 337 nm channel rose at the same moment.
- **703.4 and 685.3 track each other within about 1 % until the event and then separate** (their ratio stays between 1.017 and 1.030 from 30 to 185 s, although Ar 706.9 rose 18 % in that time). After 4 min 703.4 is nearly flat (−6 %) while 685.3 falls 22 %. Either the 703.4 window picks up the rising Ar 706.9 wing (a two-line fit puts 20 to 47 % of the window on argon, unstable between windows), or the 685.3 window carries a falling background, or both. This cannot be settled without spectra.
- **297.7 nm ("CO")** did not fall at the event (+1 %). After the event it follows the F and 439 nm channels, not the 337 nm channel. It gives no support to a CO endpoint in this run.

---

## 4. The event at 3.1 to 3.8 minutes (tasks 3 and 5)

Figures: `B01`, `B02_key_ratios_changepoints.png`, `B03_zoom_event_and_fringes.png`. Table: `tables_B/event_ramp_fits.csv`.

Each series was fitted on 120 to 300 s with a straight line, a linear ramp, and a second straight line. Intervals are 95 % from a block bootstrap of the residuals.

| Series (real wavelengths, nm) | Ramp start (s after ICP on) | Ramp end (s) | Change | Change ÷ residual scatter |
|---|---|---|---|---|
| 703.4 | 188 (186 to 188) | 224 | −23.3 % (−24.2 to −22.7) | 22 |
| 685.3 | 188 | 226 | −20.0 % (−20.4 to −19.5) | 20 |
| 387.2 | 190 (188 to 192) | 228 | +65.8 % (+62.5 to +68.5) | 64 |
| 336.9 | 190 (186 to 192) | 206 | +11.5 % (+10.2 to +13.4) | 16 |
| 439.4 | 192 (178 to 196) | 202 | +11.2 % (+8.6 to +14.4) | 9 |
| 656.5 | 202 | 230 | −11.9 % | 13 |
| 420.0 | 194 | 232 | −4.8 % | 9 |
| 750.6 | 212 | 226 | −1.0 % (plus a slope change from +6.4 to +1.5 %/min) | 2.5 |
| 703.4 / 706.9 | 188 | 218 | **−21.1 %** (−21.8 to −20.5) | 19 |
| 685.3 / 750.6 | 188 | 222 | **−20.7 %** (−21.2 to −20.2) | 20 |
| 387.2 / 336.9 | 196 | 230 | **+53.9 %** (+51.5 to +55.9) | 49 |
| 439.4 / 420.0 | 190 | 204 | +13.9 % | 17 |
| 420.0 / 750.6 | 188 | 230 | −5.7 % | 16 |
| 706.9 / 750.6 (control: same gas, similar colour) | 186 | 224 | −3.6 % | 4 |

- 16 of 20 series change by more than 8 times their residual scatter. Their ramp starts cluster at **188 to 202 s** (median 190) and their ends at **202 to 232 s** (median 225).
- The control ratios behave as controls: 706.9/750.6 and 685.3/703.4 change by 4 % and are not significant against the block-bootstrap null (family-wise p = 0.88 to 0.95).
- Plasma brightness did not jump. The argon channels moved by 5 % or less while F fell 20 % and the 387 nm channel rose 66 %. This is a change in what the plasma contains, not in how hard it is driven.
- The ramp lasts about 38 s out of 200 s. If it is the clear, that spread (about ±9 %) is what a centre-fast etch on a wafer with 145 to 152 nm of oxide would give. [inferred]

**Things recorded near the same time** [measured]

- The ICP match load capacitor stepped 44 → 43 % at 11:34:28 (147 s) and the tune capacitor 37 → 38 % at 11:34:59 (178 s). Positions are logged in whole percent, so these mark slow drift crossing a rounding boundary. They come 10 to 40 s before the event starts. Forward power stayed 100 W and reflected power read 0 W (whole watts) throughout.
- The scope-view photo is stamped 11:34. Opening Scope View does not disturb the log (no gap, no slow-down).
- Pressure during the event: 8.7 mTorr with the same ±0.4 mTorr wiggle as before and after.

**Alternative explanations that one run cannot exclude**

1. A chamber or window event: a film on the quartz window or walls burning through, or a change in coupling. Against: argon brightness barely moved, and the timing matches the thin-film extrapolation (section 5). Not excluded.
2. Something done at the tool at 11:35. See the questions at the end.

A bare-silicon wafer run with the same recipe discriminates: if the event is the oxide clear, it will be absent.

---

## 5. Thin-film interference (task 4)

Figures: `B05_fringe_expectation.png`, `B03_zoom_event_and_fringes.png`, `B06_thickness_vs_time_from_extrema.png`, `B11_ar_ratio_fringe_fits.png`, `B07_late_window_fringe_tests.png`. Tables: `fringe_theory.csv`, `fringe_observed_extrema.csv`, `fringe_extrema_pred_vs_obs.csv`, `fringe_fit_summary.csv`, `ar_ratio_early_fit.csv`, `ar_ratio_early_fit_robustness.csv`, `ar_ratio_early_fit_tc_profile.csv`, `ar_ratio_late_fit.csv`.

### 5.1 What to expect

The manual says the fibre receptacle is in the ICP source assembly, above the wafer, and describes using emission lines for reflectometry (pp. 42 and the diagnostics table). If the fibre sees the wafer, each line is the direct plasma light plus its reflection, and the reflection changes as the oxide thins.

Normal incidence, n(SiO2) from the standard fused-silica formula, Si constants typed from memory (good to a few percent). [memory]

| Channel (nm) | Oxide removed per full fringe (nm) | Fringes in 148.6 nm | Interference minimum at oxide thickness (nm) | Largest possible swing if the fibre sees only wafer-reflected plus direct light |
|---|---|---|---|---|
| 297.7 | 100 | 1.49 | 45 (and 145) | 20 % |
| 336.9 | 114 | 1.31 | 52 | 22 % |
| 387.2 | 132 | 1.13 | 65 | 23 % |
| 420.0 | 143 | 1.04 | 71 | 25 % |
| 439.4 | 150 | 0.99 | 75 | 25 % |
| 656.5 | 225 | 0.66 | 113 | 24 % |
| 685.3 | 235 | 0.63 | 118 | 24 % |
| 703.4 | 242 | 0.61 | 121 | 24 % |
| 706.9 | 243 | 0.61 | 121 | 24 % |
| 750.6 | 258 | 0.58 | 129 | 24 % |

- **The view may not be normal to the wafer.** The period grows as the view tilts: +6 % at 30° from the normal, +24 % at 60°. A side window would see almost no wafer reflection at all. The fibre position should be confirmed (questions).
- With only 149 nm of oxide there is about one fringe in the blue and half a fringe in the red. At the old rates (10.75 to 21 nm/min) one fringe would take 5 to 24 minutes, as long as the run. So "count the oscillations with a periodogram" cannot work on this wafer. The test has to be on the timing and order of single minima and on shape.
- Bare silicon reflects at least as much as oxide-coated silicon at any thickness (equal at the half-wave thicknesses, higher everywhere else in this calculation). So each channel should end at the top of its cycle when the oxide is gone, then stop moving for optical reasons.
- A 45 % fall in the 420 nm channel in the first 100 s is bigger than optics allows (25 %). So part of the first minute is plasma start-up (pressure was still rising until about 30 s), not optics.

### 5.2 Test 1: do minima arrive in wavelength order? (model-free)

**How the minima were picked, stated plainly.** What was written down before the session (literature review, section 3.2) is the prediction itself: blue cycles faster than red, the waves stop at clear, each colour ends at the top of its cycle. The numerical rule for finding minima was **not** fixed in advance. It was settled while looking at this run:

- Final rule: smooth each channel; keep extrema that exist for every smoothing length from 10 to 30 s and whose curvature is significant (|t| > 5); per channel take the most significant minimum between 20 s and the event onset.
- A first version compared curvature with single-point noise and rejected the 439.4 and 297.7 nm minima; with four points left the fit was meaningless. That was a wrong noise comparison and was corrected.
- A second version took the last minimum before the event rather than the most significant. It gives the same five blue/UV minima, but for 656.5 nm it picks a marginal wiggle at 187 s, one second before the event.
- The fit below uses the five blue/UV channels only. That choice was also made after seeing the extrema, on the argument that the red minima fall inside the start-up transient.

So every p-value in this subsection is conditional on that selection and is not a pre-registered test.

| Channel (nm) | Minimum predicted at oxide thickness (nm) | Minimum observed (s after ICP on) | Predicted from the other four (s) | Error (s) |
|---|---|---|---|---|
| 439.4 | 74.5 | 107.5 | 102.3 | +5.2 |
| 420.0 | 71.0 | 105.5 | 110.9 | −5.4 |
| 387.2 | 64.8 | 118.0 | 116.5 | +1.5 |
| 336.9 | 52.3 | 130.2 | 133.0 | −2.8 |
| 297.7 | 45.2 | 142.2 | 138.4 | +3.8 |

- A straight line through these five points gives **48.8 nm/min**, zero oxide at **196 s**, and **160 nm at ICP on**. Scatter about the line is 2.3 s.
- Generous 95 % ranges, including noise, a ±6 %/min tilt of each channel's baseline and ±3 % on the optical constants: rate 31 to 80 nm/min, zero oxide at 169 to 238 s, starting thickness 122 to 228 nm. With five points these ranges are rough.
- Three red-channel minima that were **not used in the fit** also fall near the line: 750.6 nm predicted 38 s, observed 46 s; 706.9 nm predicted 47 s, observed 50 s; 656.5 nm predicted 58 s, observed 60 s. They lie inside the start-up transient, so they count for less.
- **All eight minima together** (five blue/UV plus these three red, final rule): 51.5 nm/min, zero oxide at 192 s, 165 nm at ICP on, scatter 2.4 s. So leaving the red channels out did not create the result. With the "last minimum" version of the rule the 656.5 nm wiggle at 187 s enters instead, and the eight-point fit falls apart (90 nm/min, scatter 39 s). The eight-point result therefore hangs on one judgement about one weak channel.
- **Misses, reported in full:** the 336.9 nm maximum is predicted at 62 s and observed at 39 s. The 387.2 nm maximum (36 s) and the 297.7 nm maximum (79 s) are not seen. The 685.3 and 703.4 nm minima (48 to 52 s) did not pass the significance rule. All of these lie in the first 80 s.
- **Etching or growth?** For the five blue/UV channels, etching predicts the order 439, 420, 387, 337, 298 nm in time. A film growing from 148.6 nm would give 337, 387, 420, 439, 298. Observed: 420, 439, 387, 337, 298. That is the etching order apart from the 420/439 pair, which are 2 s apart and within error.

**How surprising is this under "it is just a start-up transient"?**

- Shuffling the wavelength labels among the five minima (120 ways): the true labelling gives the second-best straight line. p = 2/120 = **0.017**. The floor of this test is 0.008, and 420.0 and 439.4 nm are near-duplicates, so there are really about four distinct colours. Rank correlation −0.90, exact one-sided p = 0.042.
- The same shuffle over all eight minima gives p = 0.0001. Do not read much into it: most of that comes from "red minima early, blue minima late", which is two groups, not eight independent points.
- A harder question: if five minima fell at random times between 40 and 180 s, how often would they give a positive rate, extrapolate to zero oxide inside the separately measured event window, and extrapolate back to within ±20 % of the F20 thickness? About **6 %** of the time. Requiring them also to lie as close to a line as observed: 0.002 %. The last figure depends on the assumed null and should not be quoted as a significance level.

So the ordering is suggestive (p about 0.02 to 0.04, conditional on the selection), not conclusive. What adds weight is that the line, extended both ways, lands near two numbers it was not given: the F20 thickness and the event time.

### 5.3 Test 2: the two argon channels as a pair (model-based)

Dividing two lines of the same gas removes most plasma-brightness changes. The thin-film model was fitted to 420.0 / 750.6 **using only 40 to 185 s**, before the chemistry event. Free parameters: rate, clear time, wafer-view fraction g, level, and a linear drift.

| Pair | Rate (nm/min) | Clear time (s) | Thickness at ICP on (nm) | g | Fit residual | Residual of a plain cubic |
|---|---|---|---|---|---|---|
| 420.0 / 750.6 | 42.9 (40.9 to 45.0) | 202 (197 to 206) | 144 | 0.79 | 0.43 % | 1.27 % |
| 420.0 / 706.9 | 43.2 (41.8 to 44.7) | 201 (197 to 204) | 144 | 0.77 | 0.93 % | 1.51 % |

- With these settings the fit knows nothing about the F20 and nothing about the event, and returns **144 nm** (F20: 148.6) and a clear at **202 s** (event: 188 to 226 s).
- **That agreement is not robust.** The intervals in the table are statistical only. A sweep over the fit window and the drift term (24 fits, `tables_B/ar_ratio_early_fit_robustness.csv`) shows how much the answer depends on choices:

| Choice | Rate (nm/min) | Clear time (s) | Thickness at ICP on (nm) | Comment |
|---|---|---|---|---|
| Linear drift, window starts at 40 or 60 s | 40 to 45 | 197 to 207 | 139 to 147 | The "good" case above |
| Linear drift, window starts at 80 or 100 s | 32 to 35 | 218 to 227 | 121 to 126 | g runs to its upper limit (1.35 to 1.5), which is not physical |
| Quadratic drift, window starts at 40 s | 55 to 63 | 168 to 179 | 163 to 177 | Fits as well as linear (0.41 %) |
| Quadratic drift, window starts at 60 to 100 s | 43 to 59 | 335 to 571 | 277 to 459 | A second family of solutions with roughly twice the starting thickness. Fits equally well (0.35 to 0.41 %). Excluded only by the F20 thickness. |
| No drift term | 27 to 58 | 185 to 600 | 121 to 465 | Unstable: g at its limit, or the second family, or (window from 100 s) a clear at 185 to 190 s. Poor fits for early window starts (0.8 to 1.1 %). |

- Fixing the clear time and refitting everything else (window 40 to 185 s): with a linear drift the residual is lowest at 200 s (0.43 %) and clearly worse outside about 190 to 220 s (0.50 % at 190 s, 0.51 % at 220 s, 0.72 % at 180 s, 0.59 % at 230 s). With a quadratic drift the residual is flat (0.41 to 0.47 %) from 160 to 230 s. The noise floor is about 0.33 %. **So the pre-event argon ratio constrains the clear time only if the slow drift of the Ar 420/750 emission ratio is assumed to be linear.**
- What survives every choice: the ratio can be described by thin-film optics with the 420 nm minimum (71 nm of oxide) near 105 to 120 s. What does not survive: g (anywhere from 0.3 to its upper limit), and a rate or clear time to better than about ±30 %.
- If the F20 starting thickness (145 to 152 nm) is imposed, the linear-drift fits put the clear at 190 to 200 s and the rate at 44 to 49 nm/min. Then the thickness is an input, not a check.
- g near 0.3 to 0.8 across channels (0.28 to 0.55 from single blue/UV channels, 0.77 from 750.6) would mean a large part of the collected light has bounced off the wafer. That is plausible for a fibre looking down.

### 5.4 Test 3: is there a fringe pattern of a late clear after 4 minutes?

- All ten channels together, cubic drift removed per channel, shared amplitude for the predicted pattern of a clear at 7 to 14 min: amplitude −0.03 to +0.07. The family-wise 95 % null band is ±0.16. An injected pattern with g = 0.2 is found in 100 % of trials, g = 0.1 in about half.
- The argon pair alone: amplitude within ±0.07 for every assumed late clear time and both drift models. A g = 0.5 late clear would bend the 420.0/750.6 ratio by 8 to 13 % non-monotonically. The measured ratio falls smoothly by 13.6 % with no bend (`B11`, right panel).
- Periodogram of the detrended residuals: one peak near 215 s. It is the pair of 1 % steps described in section 6.2. It has the same phase and size at 420 and 750 nm, so it is not interference (the periods would differ by a factor 1.8).

Honest limits of this test:

- If the fibre does not see the wafer (g = 0), optics says nothing either way, and the early-minimum pattern would have to be a coincidence.
- **The 750.6 nm channel alone would fit a late clear.** Its +22 % rise from 4 min to the end is almost exactly what a g = 1 fringe gives if the oxide cleared at RF off (`B05`, panel d). The same rise fits "argon emission rose as the 337 nm emitter decayed and the PID added 20 % more gas". What separates the two is the blue and UV channels, which show none of the structure a late clear requires.

### 5.5 Summary of the optics

| Question | Answer | Strength |
|---|---|---|
| Fringes during the first 3.3 min? | Consistent: wavelength-ordered minima whose line extrapolates near the F20 thickness and the event time; argon-pair shape consistent but only loosely constraining | Moderate; one run; selection made after seeing the data |
| Do the fringes stop at the event? | The 420.0, 439.4, 336.9, 297.7, 706.9 and 750.6 nm channels all peak at 200 to 212 s and none shows a later optical extremum | Consistent |
| Fringes of a late clear (7 to 14 min)? | Not seen; g ≥ 0.2 excluded if the fibre sees the wafer | Moderate |
| Oscillation countable by periodogram? | No. Too few fringes in 149 nm | Not applicable |

---

## 6. Transition detection statistics (task 3)

Script `b06_transitions.py`. Tables: `matched_filter_*.csv`, `segmentation_changepoints.csv`, `cusum_late.csv`, `derivative_extremes.csv`, `bocpd_changepoints.csv`, `late_steps.csv`.

### 6.1 Method

- 24 series (10 channels, 14 ratios), log scale, 30 s after ICP on to RF off.
- Step and slope-change matched filters scanned over every time point with 15 and 30 s half-windows; a local straight line is always removed, so a constant slope cannot trigger them. Curvature can, and does: see the 40 to 170 s row below.
- Two null models built from the post-event data: (a) smooth drift plus AR(1) noise, resampled jointly across channels; (b) smooth drift plus 60 s blocks of the real residuals, the same blocks for all channels. Null (b) keeps this run's own slow wiggles and is the stricter one.
- The threshold is the 95th percentile of the **largest** statistic over all 24 series × all times × both filters × both window lengths. That is the look-elsewhere correction. Thresholds: |z| = 8.2 (AR) and 12.7 (block). 200 surrogates, so the smallest reportable p is 0.005.
- Cross-checks: piecewise-linear segmentation by exact optimal partitioning (what PELT computes) and by binary segmentation, with the penalty inflated by each series' autocorrelation time; CUSUM; smoothed derivative; Bayesian online changepoint detection on 5 s slopes.

### 6.2 Results

| Where | What | Matched filter (largest \|z\|) | Family-wise p, AR null | Family-wise p, block null | Other methods |
|---|---|---|---|---|---|
| 40 to 170 s | Curvature at the interference minima and the start-up transient | 10 to 40 | < 0.005 | Exceeded by 0 to 8 detections per 20 s bin | Segmentation puts 5 to 10 breakpoints per 20 s bin here |
| **180 to 240 s** | **The event** | **150** (387.2/750.6), 137 (387.2), 31 (703.4), 29 (685.3) | **< 0.005** | **< 0.005** (31 of 37 detections in the 180 s bin exceed the block threshold) | 17 segmentation breakpoints in 190 to 210 s; Bayesian detector resets at 192 to 197 s in every F and CN series; largest smoothed slopes of the run: −56 %/min (703.4), +88 %/min (387.2) |
| 400 s (11:38:42) | Step up of 0.4 to 1.7 % in all single channels | 8.3 | about 0.05 in one series, larger in the rest | 0.6 to 1 | Breakpoint in 5 series; CUSUM maxima here in 9 of 12 series (p = 0.01 to 0.07 each, not corrected for 12 series) |
| 611 s (11:42:12) | Step up of 0.1 to 2.0 % in all single channels | 10.0 | 0.005 to 0.03 for 420.0, 387.2, 750.6 | 0.6 to 0.9 | Breakpoint in 6 series; CUSUM maxima of 750.6 and 420.0 |
| Elsewhere after 270 s | Nothing above either threshold | < 7 | 0.6 to 1 | 1 | |

Reading the late features:

- They are real in the sense of exceeding random noise, but they do not exceed this run's own slow wiggles.
- They are common-mode. Sizes at 400 s and 611 s: 750.6 nm +0.7 / +0.7 %; 420.0 nm +0.7 / +1.0 %; 387.2 nm +1.4 / +2.0 %; 685.3 nm +1.1 / +0.1 %. In ratios: 685.3/750.6 +0.4 / −0.6 %; 420.0/750.6 0.0 / +0.3 %.
- They coincide with the two deepest pressure dips after 4 min (7.8 mTorr at 400 s; 6.7 mTorr at 611 s) and with bumps in the rate at which the PID added gas (`B08_late_window_steps.png`). The slow residuals of the bright channels correlate with the pressure residual at r = 0.5 to 0.6, the OES leading the gauge by about 10 s.
- They bracket the window that agent A flagged as unexplained (+6.5 to +10 min, pressure sagging while flow rose). In that window the bright channels sag about 1 % against their drift and step back at 10.2 min. The F/Ar ratios show nothing.
- **The 611 s step sits 17 s after the time a 15 nm/min etch would clear (594 s).** It is tempting to call it the endpoint. It is 1 %, common-mode, tied to a pressure dip, has a twin at 400 s, and vanishes in the ratio. It is not evidence of an endpoint.

**Statement required by the brief:** in the window where the historical rates predict a clear (7.1 to 13.8 min), no transition is distinguishable from drift and process wiggle in any channel or ratio.

---

## 7. Ratios (task 2)

Table: `tables_B/ratio_metrics.csv`. Figure: `B02`, `B04_correlation_heatmap.png`.

All numbers are for 4 min to RF off. "Mid-band" means what is left after removing a cubic drift and smoothing over 10 s: the steps and PID wiggles.

| Ratio (nm) | Kind | Drift over the window | Drift vs numerator alone | Mid-band variance vs numerator alone | Scan-noise variance vs numerator alone | Event change | Event ÷ mid-band scatter |
|---|---|---|---|---|---|---|---|
| 685.3 / 750.6 | classic F/Ar | −36 % | 1.7× worse | 0.50 | 0.96 | −23 % | 95 |
| 703.4 / 750.6 | classic F/Ar | −23 % | 3.8× worse | 0.46 | 0.95 | −26 % | 105 |
| 703.4 / 706.9 | same colour, optics cancel | −20 % | 3.3× worse | 0.51 | 0.98 | −23 % | 89 |
| 685.3 / 706.9 | nearly same colour | −33 % | 1.5× worse | 0.54 | 0.93 | −20 % | 80 |
| 439.4 / 750.6 | SiF candidate / Ar | −35 % | 1.7× worse | 0.38 | 0.96 | +3 % | 13 |
| 439.4 / 420.0 | same colour | −24 % | 1.2× worse | 0.28 | 0.94 | +8 % | 37 |
| 297.7 / 750.6 | "CO" / Ar | −37 % | 1.6× worse | 0.45 | 0.96 | −3 % | 13 |
| 387.2 / 750.6 | CN / Ar | −56 % | 1.2× worse | 0.36 | 0.98 | +61 % | 227 |
| **387.2 / 336.9** | CN / N2 | **+2.5 %** | **0.05×** | 0.39 | 1.12 | +53 % | 192 |
| 336.9 / 750.6 | chamber state | −57 % | 1.2× worse | 0.48 | 1.22 | +5 % | 34 |
| 420.0 / 750.6 | blue / red, same gas | −14 % | 3.2× worse | **0.10** | 1.39 | −4 % | 56 |
| 706.9 / 750.6 | control | −3.8 % | 0.22× | 0.37 | 0.99 | −4 % | 21 |

What this says:

- **No ratio to argon removes the slow drift. It makes it worse.** After the event the argon channels rise (+18 to +22 %) while everything else falls (−6 to −49 %), so dividing adds the two. The belief that "F/Ar cancels drift" is false for this run.
- **Ratios do remove roughly half of the mid-band variance** (the 1 % steps and PID wiggles): 44 to 72 % for the chemistry ratios, 90 % for 420.0/750.6.
- Dividing by the bright 750.6 nm line costs nothing in scan noise. Dividing by the dim 706.9 nm line costs nothing either, because the F windows are dimmer still.
- Only same-family ratios are flat: 387.2/336.9 (+2.5 % in 10 min) and 706.9/750.6 (−3.8 %).
- Correlation with the PID flow: the mid-band residuals of the ratios to argon correlate negatively with CF4 flow (r = −0.26 to −0.63). Single channels correlate positively with pressure (r = 0.1 to 0.4). The effect is small (a few tenths of a percent) next to a 20 % event.
- For detecting the event, what matters is the last column. Best: 387.2/750.6 and 387.2/336.9, then the four F/Ar ratios (80 to 105). All are far above 1.

Recommendation: use **703.4/706.9** (the two windows are 3.5 nm apart, so the optics nearly cancel, provided both see the wafer equally) with **685.3/750.6** as a cross-check. Keep 387.2/336.9 as a diagnostic only; it needs nitrogen, which is contamination and will not be the same next time.

---

## 8. Etch rate, expected windows and the F20 reading (task 5)

### 8.1 Where a clear would fall

Starting thickness 148.6 nm, clock starts at ICP on (11:32:01.5).

| Assumed rate (nm/min) | Source | Clear at (min) | PC clock | What the OES shows there |
|---|---|---|---|---|
| 7 | last quarter (different recipe) | 21.2 | not reached | The wafer would have 52 nm left at RF off. Conflicts with F20 "0.0". |
| 10.75 | minimum if clear at RF off | 13.83 | 11:45:51 | Nothing |
| 12.7 | old SOP | 11.7 | 11:43:43 | Nothing |
| 15 | "new turbo" | 9.9 | 11:41:56 | A 1 % common-mode step 17 s later, tied to a pressure dip (section 6.2) |
| 20.9 | old SOP, blank oxide | 7.1 | 11:39:08 | A 1 % common-mode step 26 s earlier, same kind |
| **39 to 47** | **this analysis, if the event is the clear** | **3.1 to 3.8** | **11:35:09 to 11:35:47** | **The event** |

Rate estimates under the early-clear reading:

- From the event timing and the F20 thickness alone (no optics): 47 nm/min if the first silicon appeared at 188 s; 40 nm/min for the slowest area (152 nm) if it cleared at 226 s.
- From the slope of the interference-minima line: 49 nm/min (rough range 31 to 80). From the argon-pair fit: 32 to 63 nm/min depending on modelling choices (section 5.3).
- A single working number: **about 44 nm/min, uncertain by roughly ±15 % even if the reading is right.**
- The 165 s of bias-only plasma before ICP does not seem to have removed much: the minima line extrapolates to 160 nm at ICP on, above the F20 value, not below it. [inferred, weak]

Is 44 nm/min believable? It is 2 to 6 times the historical numbers. Things that could contribute, none of them shown: bias was continuous today while earlier runs may have been pulsed; the plasma was 5 to 7 times brighter per unit exposure than the September baseline if today's exposure was 500 ms; the 7.65 nm/min figure came from a different recipe with bias off; older figures may be total thickness divided by total time on runs that had already cleared, which gives a number that is too low. A rate of this size is ordinary for an ICP tool. [inferred]

**If it is right, the practical consequence is large:** the standard recipe over-etches a 110 to 150 nm oxide by a factor of 3 to 4, and every silicon surface under it has seen about 10 minutes of CF4 plasma.

### 8.2 What the F20 "0.0 nm" can and cannot mean

- **Detection limit.** A standard F20 is specified from about 15 nm upward (the UV version goes lower). [memory; check the label on the unit] Below that the oxide changes the reflectance very little: by my thin-film calculation 10 nm of oxide lowers silicon's reflectance by only 2.3 % at 400 nm and 0.7 % at 800 nm; 5 nm by 0.6 % and 0.2 %.
- **Stale baseline.** The F20 turns counts into reflectance using the reference measured at baseline time. If the lamp is 1 % brighter two hours later, every reflectance reads 1 % high. A simple fit over 400 to 850 nm then reads a true 10 nm film as 6 nm; at 2 % brighter it reads **0.0**. If the lamp is 1 % dimmer, bare silicon reads as 8 nm. [my calculation with a uniform scale error; the F20's own fit differs in detail]
- **So three readings of exactly 0.0 most likely mean the fit hit its lower limit.** That happens when the measured reflectance is at or above the bare-silicon model, which a brighter lamp produces whether 0 or 10 nm is left. It supports "less than roughly 10 to 15 nm at those three spots". It does not support "0.0 nm".
- **It does matter that no new baseline was taken, but only at the thin end.** The 149 nm pre-etch values rest on the shape of the spectrum and are robust (fit above 0.99). The post-etch zeros rest on the absolute level, which is exactly what a stale baseline corrupts.
- **Over-etched silicon.** Ten minutes of CF4 plasma on bare silicon can leave a few nm of fluorocarbon film and some roughness. Both lower the reflectance, most in the blue, so the F20 would report them as a thin "oxide", not as zero. Zeros therefore argue mildly against heavy roughening or thick polymer at those spots. [inferred]
- **Positions.** Three unrecorded spots do not show that the edge is clear. The archive's one data point had the edge etching slower than the centre.
- **The F20 cannot distinguish an early clear from a late one.** Both leave bare silicon.

What would settle the wafer's state, cheapest first:

1. Look at it. Thermal oxide near 150 nm is clearly coloured; bare silicon is plain grey. Any coloured ring at the edge or under a clamp is leftover oxide. Photograph it.
2. Re-measure with a fresh baseline: the same five positions plus four points 5 to 10 mm from the edge, and a bare silicon wafer measured in the same session as the control. Record goodness of fit each time.
3. If the lab has an ellipsometer, one centre point resolves 0 to 15 nm.
4. Next time, lay a small silicon chip on the wafer as a shadow mask. The step at its edge, measured with a profilometer, gives oxide plus silicon removed, which is the only way to see the over-etch depth.

---

## 9. Endpoint rule prototypes (task 6)

Script `b07_endpoint_algorithms.py`. Figures: `B09_algorithm_trigger_demo.png`, `B10_algorithm_sensitivity.png`. Tables: `algo_*.csv`.

**This is hypothesis generation.** There is one run and no independent clear time, so "the rule fired at the event" is not accuracy. What can be learned is whether a rule fires once, how much margin it has, and how sensitive it is. All filters use past samples only.

| Rule | Signal (nm) | Default settings | Fires at (s after ICP on) | PC clock | Margin |
|---|---|---|---|---|---|
| A, level | 703.4 / 706.9 | 5 s smoothing, reference = own mean at 60 to 90 s, threshold −8 %, hold 5 s | 203 | 11:35:24 | Final change 3.1× the threshold; threshold 3.3× the largest pre-event excursion (−2.4 %) |
| A, level | 685.3 / 750.6 | same | 204 | 11:35:25 | 3.1× and 3.2× |
| B, slope | 703.4 / 706.9 | 15 s trailing slope, threshold −15 %/min, hold 5 s, armed at 60 s | 200 | 11:35:21 | Peak slope −64 %/min, 4.3× the threshold; threshold only 1.2× the steepest slope elsewhere (−12 %/min) |
| B, slope | 387.2 / 336.9 | threshold +25 %/min | 205 | 11:35:26 | 3.6× and 1.7× |
| D, optical "fringe stop" | 420.0 | rising ≥ 3 %/min for 20 s, then ≤ 0.5 %/min for 5 s | 217 | 11:35:38 | Fires inside 188 to 241 s in all 243 parameter sets tried (median 218 s, middle half 214 to 221 s) |
| Vote, 2 of {A, B, D} | | | 203 | 11:35:24 | |

For reference: F starts to fall at 188 s, the interference-minima line reaches zero oxide at 196 s, F stops falling near 226 s. So these rules fire 15 to 25 s before the wafer-wide change is complete. A production rule would add a fixed over-etch time after the trigger.

Sensitivity (288 to 396 settings per rule and signal; persistence 0.5 to 10 s; arming 30 to 120 s):

- **Level rule, 703.4/706.9:** fires inside 188 to 241 s for thresholds from 3 % to 20 % at any smoothing from 2 to 20 s (198 to 231 s). At 2 % it fires early (182 to 194 s). At 25 % or more it fires minutes late, on drift (260 to 430 s). Overall 314 of 396 settings fire in the event, 10 early, 72 late.
- **Slope rule, 703.4/706.9:** fires at 198 to 214 s for thresholds from 8 to 40 %/min. At 5 %/min or less it can fire early (96 to 186 s). At 50 %/min or more it may not fire at all.
- **Slope rule, 387.2/336.9:** needs at least 15 %/min; lower thresholds fire at 102 to 127 s, on the interference minimum.
- **Arming matters.** With arming at 30 s some rules fire on the start-up transient. Use 60 s or more.

Drift check (start the same rule at 240 s, after the event, and let it run on the remaining 9.7 min):

- The level rule on 703.4/706.9 fires on drift alone after 134 s at a 5 % threshold, 204 s at 8 %, 324 s at 12 %; not at 20 %. On 685.3/750.6 it fires at every threshold tried. **A level rule on F/Ar will eventually fire with no endpoint at all.** Before the event the same ratios drifted only 2.5 % in two minutes, but there is no guarantee for other runs.
- The slope rule does not fire on drift at 15 %/min. At 8 %/min it fires once on 685.3/750.6. So a slope rule is safer against drift, with less margin against wiggles.

What PLASMICON's Wait For could do (manual pp. 50 to 53): only an expression with arithmetic and comparisons. No smoothing, no self-reference, no hold time, no time-out. On raw 0.5 s samples of this run:

| Expression | Before the event | After the event | First true after a 60 s wait |
|---|---|---|---|
| (703.4) / (706.9) < 0.70 | 0.775 to 0.834 | 0.476 to 0.632 | 202 s |
| (685.3) / (750.6) < 0.125 | 0.139 to 0.149 | 0.069 to 0.113 | 203 s |
| (387.2) / (336.9) > 0.68 | 0.499 to 0.545 | 0.797 to 0.866 | 216 s |

These absolute levels come from one run. Nothing says they repeat. Two further blockers: the manual says the recipe engine only accepts channels named `CH1` to `CH10`, and today's channels have custom names; and an expression that never becomes true would hold the step open with no documented time-out.

---

## 10. What is established, supported, or open

| Statement | Status |
|---|---|
| OES and process logs are complete for the whole plasma | Established [measured] |
| A multi-channel change occurs at 188 to 226 s, far outside drift and noise | Established [measured] |
| No comparable change later; only 1 % common-mode steps tied to pressure | Established [measured] |
| Ratios to argon do not remove the slow drift in this run | Established [measured] |
| Pressure 6.7 to 9.5 mTorr, flows +20 % during the step | Established [measured] |
| The fibre sees wafer-reflected light and the channels carry thickness fringes | Supported, moderately (order of minima p about 0.02 to 0.04, conditional on a selection made after seeing the data; the line extrapolates near the F20 thickness and the event time); one run |
| The event is the oxide clear; rate about 39 to 47 nm/min | Best-supported hypothesis; **not validated** |
| F falls and CN/SiF rise because silicon is exposed | Plausible interpretation [inferred]; conflicts with the literature review's expectation that F rises slightly or changes little at clear |
| The wafer is clear everywhere | Open; F20 says below roughly 10 to 15 nm at three unknown spots |
| Line identities (F, CN, N2, SiF, CO) | Open; no spectrum saved |
| Why argon rises and the rest falls for 10 minutes after the event | Open (nitrogen decay, PID flow, silicon etching, surface change are all candidates) |
| Source of the 337/357 nm emitter | Open |
| Any of this repeats | Open |

---

## 11. Session 2 plan: get ground truth (task 7)

Constraints: 3 hours; no load lock; Session 1 took 72.6 min from MECH1 start to gas-on (agent A), of which 42.5 min to the SOP's 3e-4 Torr. So plan **one plasma run**. SOP safety rules and the shutdown sequence are never shortened. Changing the "Do process" time is the one recipe edit the SOP allows; get the professor's agreement for a 2-minute run.

### 11.1 The one run that tests the hypothesis: an interrupted etch

- Fresh oxide wafer from the same box. Five-point F20 map with a fresh baseline, positions sketched, goodness of fit written down.
- Same recipe, same OES settings, **"Do process" = 2 min 0 s**. Read the units in the edit dialog before typing. Save As a new name.
- Stop is automatic at the end of the step. Do not stop by hand on the OES trace.
- F20 afterwards at the same five points, with a fresh baseline taken within 15 minutes.

The prediction uses only the event time and the F20 thickness (148.6 nm, constant rate, clear somewhere in 188 to 226 s). It does not depend on the optics.

| Stop after ICP on | Predicted oxide left if the event was the clear | If 20.9 nm/min | If 15 nm/min | If 10.75 nm/min |
|---|---|---|---|---|
| 100 s | 70 to 83 nm | 114 | 124 | 131 |
| **120 s** | **54 to 70 nm** | **107** | **119** | **127** |
| 150 s | 30 to 50 nm | 96 | 111 | 122 |

- 120 s is chosen because the answer (about 60 nm) is well inside the F20's reliable range, the hypotheses differ by about 40 nm or more, the 420, 439 and 387 nm minima (105 to 118 s in Session 1) should already have passed, and there is about a minute of margin before the earliest predicted clear.
- **Pass:** centre thickness 45 to 75 nm (the prediction widened for run-to-run rate changes). If the 420.0 nm trace also shows its minimum 10 to 20 s before the stop, the fringe-to-thickness mapping is confirmed as well. Then the 188 to 226 s event being the clear becomes the only reasonable reading, and the rate is measured directly.
- **Fail (more than 100 nm left):** the early-clear reading is wrong, the first three minutes were a start-up transient, and the analysis goes back to the late window with a longer run.
- **In between (75 to 100 nm):** the rate differs between runs. Still a valid, documented rate.

Note the bias-only phase. In Session 1 it lasted 165 s while GV1 was set by hand. It differs from run to run. Write down bias-on and ICP-on times and try to keep the GV1 handling similar.

### 11.2 Things to do in the same session at no extra pump-down

Before pump-down (pumps off):

1. **Session 1 wafer:** photograph it, note the colour, re-measure five points plus four edge points with a fresh baseline. Measure a bare silicon wafer in the same sitting and write down what the oxide recipe reports for it.
2. **Scan Setup:** photograph it. Write exposure and number of scans. Change nothing. Today's levels leave only a 1.4 to 1.7× margin at ignition.
3. **Channels:** keep the ten wavelengths exactly as they are, so the two runs can be compared. Optionally point the two unused rows (179.8 nm) at 777.2 nm (atomic oxygen: should fall when the oxide is gone) and 288.2 nm (atomic silicon: should rise when silicon is exposed). Both are candidates by position only. Names stay untouched.
4. **Fibre:** photograph where the fibre enters the chamber.
5. **Wait For readiness, read-only:** in the recipe editor open a Wait For step, tick Expression, open the Expression Builder, photograph the tag list, press Cancel. The question is whether the twelve custom-named OES channels appear as usable tags. Do not save anything.

During the run:

6. **Full spectra, only if the snapshot test was clean.** Saved spectrum files would settle the line identities. But last quarter the OES log slowed down after a snapshot, and Session 1 only shows that *opening Scope View* is harmless; no snapshot was taken during the scan. A stall near 100 to 120 s would land on the 420 nm minimum, which is part of the pass criterion. So:
   - If the plan's snapshot test (block E3: log rows per minute before and after test snapshots) was done in Session 1 and came out clean, or is done during this pump-down and comes out clean: take one snapshot at about 30 s after ICP on and save the file.
   - If the test was not done or showed a slow-down: take no snapshot during this 2-minute run. Take the spectra in Session 3, where a stall after the event costs nothing.
7. Photograph the Gas, ICP and Biasing screens once (DC bias is not in the data log).

After the run:

8. Copy the Trend export, the OES CSV and the PLASMICON data log, as today.

### 11.3 Sessions 3 and 4

- **Session 3: through-clear with small over-etch.** Fresh oxide wafer, "Do process" = 4 min 30 s (about 45 to 80 s past the predicted clear). Snapshots at 60, 150, 215 and 255 s if the snapshot test allows; otherwise two, at 60 s and 255 s. Expect the same event at about 190 to 225 s if the starting thickness is the same, and the F20 at its floor at all five points with a fresh baseline. This is the reproducibility test and the first check of trigger times against a second run.
- **Session 4: bare silicon control,** same recipe, 4 min 30 s. Expect no interference minima and no event. If the event appears on bare silicon, it is not the oxide clear.
- If a second pump-down ever fits in one session, the control goes there.
- Only after these: thicker oxide (a 300 nm wafer would give two full blue fringes and a clear near 7 min at the same rate, a much stronger fringe test), then resist-patterned oxide, then a Wait For rule under supervision with a hard time limit.

### 11.4 What would make the data good enough to claim an endpoint

1. One interrupted run whose F20 thickness matches the fringe prediction within ±10 nm.
2. Three through-clear runs on blanket oxide, on different days, where the F/Ar drop and the fringe stop occur at times consistent with thickness ÷ rate within ±10 %.
3. One run stopped 15 to 45 s after the event with the F20 at its floor at five points including near the edge, fresh baseline.
4. One bare-silicon control with no event and no fringes.
5. Line identities checked on saved spectra from an oxide run and the silicon run.
6. A fixed rule (signal, smoothing, threshold, hold, arming) that fires exactly once in every through-clear run and never in the control or in a deliberately long over-etch.
7. Recorded for every run: pressure trace, flows, nitrogen index (336.9/750.6 at 60 s), time since vent. The nitrogen level today was high and falling; if it differs next time, the 387 nm signals will too.

---

## 12. Caveats

- One run. Every rate, level and threshold here is from 2026-12-02 only.
- No spectrum file. Line labels are by position; the photo was read by eye.
- Optical constants were typed from memory and normal incidence was assumed. Fringe positions depend mainly on n(SiO2) and are good to a few percent; absolute reflectances are less certain.
- The exposure time is unknown. Counts cannot be compared with last quarter in absolute terms.
- The thin-film fit of the argon ratio has five free parameters on a smooth curve, and its rate and clear time move by ±30 % with the drift model and fit window (section 5.3). It is a consistency check, not a confirmation, and it is not independent of the minima test: both use the 420 nm channel and the same optics.
- The extremum rule was developed on this run, in three versions (section 5.2). The five-channel subset was chosen after the extrema had been seen. The p-values for the ordering are conditional on those choices. All extrema found by the final rule are listed in `fringe_observed_extrema.csv`, including the ones that do not fit.
- The "random minima" probability (6 %) depends on the assumed null and on the ±20 % tolerance. It is an illustration.
- The direction of the chemistry change (F down at clear) is an interpretation. The literature review expected the opposite sign or little change, and the "CO" window did not respond.
- The block-bootstrap null is built from the post-event data, which contain the 1 % steps. That makes it conservative for late features and irrelevant for the event, which exceeds both nulls by a factor of ten.
- Surrogate counts are small (200 to 300), so p-values are quoted only to their floor.
- Pressure, flow and match data were used only to look for correlates. Their interpretation is agent A's.

---

## QUESTIONS FOR STUDENT

1. **Scan Setup.** What exposure time and number of scans were actually set? The files show one point every 0.5 s, which rules out 500 ms × 10. Is there a photo?
2. **11:34 to 11:36.** The scope photo is stamped 11:34. Did you press Stop/Start Scan or Get Background, or open any dialog, between 11:34 and 11:36? The files show no restart at all; the scan ran from 11:26:44. Where does "restarted about 11:34" come from (phone clock)?
3. **GV1.** Did you touch GV1, or anything else on the tool, after ICP ignition (11:32) and in particular near 11:35, 11:38:40 or 11:42:10?
4. **Fibre.** Where does the OES fibre attach: on top of the ICP source looking down at the wafer, or at a side window? A photo would do.
5. **F20 after the etch.** Which three spots? What goodness of fit did each "0.0" have? Which F20 model is it (the label, or the wavelength range in the software)? Was a bare silicon wafer measured on the same day, and what did the oxide recipe report for it?
6. **The wafer.** What does it look like now: uniform grey, or any coloured ring at the edge or clamp marks? Any haze? Please keep it and photograph it.
7. **Old rates.** For the 7, 12.7 and about 15 nm/min numbers: was oxide still on the wafer afterwards and measured, or was it total thickness divided by total time on a wafer that came out clear? Was bias pulsing on in those runs?
8. **Spectra and the snapshot test.** Was any snapshot file saved today, or only the photo? Did you do the plan's snapshot test during pump-down (block E3: copy the OES log twice 60 s apart before and after taking test snapshots)? If yes, what were the three row counts? This decides whether snapshots are safe during a run.
9. **Nitrogen.** The channels at 336.9 and 387.2 nm were as bright as argon and halved during the run. How long was it from vent to plasma? Was the CF4 line last flushed with Ar or N2? Is there a manifold photo from today showing what feeds CH1 and CH4?
10. **Next wafer.** Are there more wafers from the same box (145 to 152 nm)? Is a 2-minute "Do process" acceptable to the professor for Session 2?
11. **Other metrology.** Does the lab have an ellipsometer or a profilometer you can use?

---

## Files

Report: `B_ENDPOINT_SIGNAL_ANALYSIS.md` (this file).

Scripts (`scripts_B/`, run in this order; each is standalone, Python 3 with numpy, pandas, scipy, matplotlib):

| Script | Does |
|---|---|
| `b00_common.py` | Loaders, channel map, timeline, thin-film optics, helpers |
| `b01_load_align.py` | Checks that the three OES records are one stream; plasma times; tidy tables |
| `b02_channel_characterization.py` | Section 3; figures B01, B04 |
| `b04_ratios.py` | Section 7 |
| `b05_fringes.py` | Section 5.1, 5.2, 5.4; figures B03, B05, B06, B07 (about 4 min) |
| `b05b_ar_ratio_fringe_fit.py` | Section 5.3 including the robustness sweep; figure B11 (about 4 min) |
| `b06_transitions.py` | Sections 4 and 6; figures B02, B08 (about 3 min) |
| `b07_endpoint_algorithms.py` | Section 9; figures B09, B10 |
| `b08_summary_figure.py` | Figure B00 (re-runs b05b) |

Figures (`figures_B/`):

| File | Shows |
|---|---|
| `B00_one_page_summary.png` | One-page summary |
| `B01_all_channels_normalized.png` | All channels and process variables vs time since ICP on |
| `B02_key_ratios_changepoints.png` | Six ratios, changepoints, family-wise thresholds |
| `B03_zoom_event_and_fringes.png` | First 5 minutes of every channel with observed and predicted extrema |
| `B04_correlation_heatmap.png` | Channel correlations: raw, slow part, fast part |
| `B05_fringe_expectation.png` | Reflectance vs thickness, period vs angle, early and late clear predictions |
| `B06_thickness_vs_time_from_extrema.png` | Thickness-versus-time line from the minima |
| `B07_late_window_fringe_tests.png` | Periodogram and late-clear template test |
| `B08_late_window_steps.png` | The 1 % steps against pressure and PID action |
| `B09_algorithm_trigger_demo.png` | Rule prototypes and their triggers |
| `B10_algorithm_sensitivity.png` | Trigger time vs rule parameters |
| `B11_ar_ratio_fringe_fits.png` | Argon-pair thin-film fit (early) and late-clear test |

Tables (`tables_B/`): `oes_trend_0p5s_realnames.csv`, `process_1s_window.csv`, `channel_map.csv`, `timeline_B.csv`, `channel_characterization.csv`, `channel_levels_vs_archive_spectra.csv`, `corr_*.csv`, `ratio_metrics.csv`, `fringe_theory.csv`, `fringe_observed_extrema.csv`, `fringe_extrema_pred_vs_obs.csv`, `fringe_fit_summary.csv`, `ar_ratio_early_fit.csv`, `ar_ratio_early_fit_robustness.csv`, `ar_ratio_early_fit_tc_profile.csv`, `ar_ratio_late_fit.csv`, `late_clear_template_alpha.csv`, `late_clear_injection_power.csv`, `event_ramp_fits.csv`, `matched_filter_*.csv`, `segmentation_changepoints.csv`, `cusum_late.csv`, `derivative_extremes.csv`, `bocpd_changepoints.csv`, `late_steps.csv`, `algo_*.csv`, and the run logs `b0x_log.txt`.
