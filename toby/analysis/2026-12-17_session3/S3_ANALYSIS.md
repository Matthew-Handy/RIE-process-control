# Session 3 (2026-12-17) analysis: W2 etched through, recipe B1, 5:00 process step

All times are the tool PC clock. "t" means seconds after plasma on (11:22:48.8 in the OES clock, 11:22:49.3 in the PLASMICON log; the two clocks differ by about 0.5 s). Scripts and their printed output are in this folder (list at the end). Nothing here was copied from earlier analyses without being recomputed from the raw files.

## 1. Plain-language summary

- **The oxide cleared, and the light from the plasma showed it.** Between about 100 and 135 s after the plasma came on, the two fluorine channels (703.4 and 685.3 nm) dropped by about a quarter and the 387.2 nm channel rose by about 60 %. They then stayed at the new level until the plasma went off at 300 s.
- **The test written down before the run was passed.** The rule was: 703.4 at least 15 % below its 70 s value and 387.2 at least 30 % above its lowest value, both lasting 30 s. Both became true at 118 s and stayed true for the remaining 182 s.
- **Nothing happened at the time the Session 1 change had occurred** (189 to 226 s), nor anywhere else between 150 and 300 s. So the change follows how much oxide there is, not how long the chamber has been running. The Session 1 change was the oxide clearing. This is now supported by two wafers of different thickness plus one run (Session 2) where the oxide was not cleared and no change appeared.
- **Etch rate: about 39 to 45 nm/min for this recipe.** Today's clear came about 15 s later than the Session 2 rate predicted. The rate was about 13 % lower today, or this already-etched and stored surface was slow to get going, or the 9 Dec thickness reading used as the starting point was off. Today's run cannot tell these apart. A start-up delay common to every run does not explain it (section 4).
- **A usable endpoint signal exists:** the ratio of the 387.2 channel to the 703.4 channel more than doubles at the clear in both runs that cleared, and wandered by at most 13 % otherwise. A simple rule on that ratio would have flagged "clearing has started" about 15 s into the change and "change finished" about 20 s after the change finished, in both runs, with no false flag in Session 2. That is two positive cases and one negative case, and the rule was tuned on those same three runs, so it is a candidate, not a validated recipe.
- **What the 387.2 nm signal actually is remains unknown.** The one full spectrum we saved was taken before the clear and shows no peak at 387.2 nm. Saving one spectrum before and one after the clear next time will answer this.
- **The F20 map does not measure the leftover thickness.** Eight spots read exactly 10 nm and the ninth 10.16 nm. That is the look of a fit pinned at a lower limit. Read it as "about 10 nm or less, below what the F20 can measure", not as 10 nm of oxide.
- **Pump-down:** the logs support the observation that the mechanical-pump stage has become slower. On 12-16 the pressure reading stalled near 2e-3 Torr and never reached 1e-3 Torr in 72 minutes, compared with 28 minutes on 12-02. However, the gauge used for that reading is not trustworthy at the 1e-3 Torr level (section 9), so part of the difference may be the gauge. The turbo stage was not slower.

## 2. What happened, in order (from the logs)

| Clock time | t (s) | Event | Source |
|---|---|---|---|
| 12-16 14:26:24 | | Mechanical pump on (start of this pump-down; 20.9 h before the run) | DATALOG 12-16, pump contactor |
| 11:09 to 11:20:12 | | Gauge isolation open; Vacuum Pressure fell to 4.0e-5 Torr and was still falling about 10 %/min | DATALOG, PRES1 |
| 11:20:29 | -140 | VE01 and VE04 open; flows reach 5.58 / 25.10 sccm by 11:20:55 | DATALOG |
| 11:21:00 to 11:21:30 | | Process Pressure brought from 1.8 to 8 mTorr (GV1 set by hand) | DATALOG, PRES2 |
| 11:22:49.3 | 0 | ICP and bias on in the same second. No bias-only phase | DATALOG; OES light appears 11:22:48.8 |
| 11:23:42.8 | 54 | Full-spectrum snapshot saved | Snapshot file header |
| about 11:24:27 to 11:25:02 | 98 to 133 | The optical change (section 3) | OES Trend export |
| 11:27:48.8 | 300.0 | Last lit OES sample; RF off at 11:27:49.4 | Trend export, DATALOG |
| 11:28:09 | | Gas valves closed | DATALOG |
| 11:33:08 to 11:37:56 | | Purges: Ar 50 sccm for about 2.4 min, then MFC04 at 45 sccm for about 2.3 min | DATALOG |
| 11:43:22 | | Mechanical pump off | DATALOG |
| 11:44:06 to 11:45:16 | | Vent valve open; Process Pressure reads its 10 Torr ceiling | DATALOG |

Established:
- Plasma duration was 300.0 s by the OES and 300 s by the RF flags.
- The snapshot was taken 54 s after ignition, not "a few seconds" as the file name says. It is therefore a spectrum of oxide still being etched.
- **Saving a snapshot did not disturb either log.** The Trend export keeps its 0.5 s step and the disk log its 1.5 s step straight through 11:23:42.8, with no jump in any channel (largest sample-to-sample change in 750.6 nm within 5 s of the snapshot: 0.9 %). This closes the open question about snapshots.
- All three OES records agree: Trend export (0.5 s), disk log (1.5 s) and the OES columns in the PLASMICON log (1 s). All 12 channels, including both fluorine channels, are present in the PLASMICON log this time.

Process conditions during the plasma:

| Quantity | Session 3 | Session 2 (same recipe) | Note |
|---|---|---|---|
| Process Pressure, whole plasma | 8.74 mTorr mean (SD 0.46) | 7.27 (SD 0.33) | S3 rose from about 8.4 (60 to 150 s) to 9.3 (250 to 300 s), +0.23 mTorr/min |
| Process Pressure, first 120 s | 8.42 mTorr | 7.27 | GV1 is hand-set; 1.2 mTorr higher today |
| MFC01 (Ar) | 5.580 sccm, SD 0.007 | 5.57 | flat |
| MFC04 (CF4) | 25.099 sccm, SD 0.003 | 25.10 | flat |
| Chiller water | 2.52 L/min, 19.1 C | not logged | flat |
| ICP match (load / tune) | 43 / 38 to 37 at ignition, then fixed | not logged | one step at ignition only |
| Bias match (load / tune) | 31 to 32 / 36 to 33 at ignition, then fixed | not logged | one step at ignition only |

Cautions on this table:
- RF "forward power" reads exactly 100.0 and 20.0 W and "reflected" reads exactly 0 for every sample. As found before, these columns repeat the setpoint and are not measurements. Delivered power and DC bias are not known for this run (no Biasing-screen photo was reported).
- The "Throttle Valve Reported Position" column is a constant 40 all day. It is not GV1 and carries no information.
- The pressure gauge wandered by about 1 mTorr with no plasma and nothing changing (7.0 to 9.3 mTorr during the hold before ignition). The slow 1 mTorr rise during the plasma is therefore only "likely real"; see section 8.

## 3. Did the oxide clear, and when?

### 3.1 The pre-registered test (applied exactly as written, before anything else)

Rule from the lab sheet: "703.4 drops at least 15 % below its 70 s value and 387.2 rises at least 30 % above its lowest value, and both last 30 s or more."

Definitions I fixed before computing: "70 s value" = mean of 67.5 to 72.5 s; "lowest value" = running minimum of 387.2 after the first 20 s; no smoothing (a 5 s trailing mean was also tried and moved the answer by 1 to 2 s).

| | 0.5 s Trend export | 1.5 s disk log |
|---|---|---|
| 703.4 at 70 s | 2,321 counts | 2,326 |
| 387.2 minimum | 5,270 counts at 72 s | 5,270 at 72 s |
| 703.4 condition first true (start of a stretch of 30 s or more) | 118.0 s | 118.5 s |
| 387.2 condition first true | 113.5 s | 114.0 s |
| Both true | **118.0 s** | 118.5 s |
| Both held for 30 s (rule satisfied) | **148.0 s** | 148.5 s |
| Level at the end of the run | 703.4: -30 % vs 70 s; 387.2: +57 % vs minimum | same |

**Result: detected.** Once true, both conditions stayed true for the rest of the run (182 s). This maps to outcome A of the decision table in the 16 Dec plan review: one event in the predicted window, nothing later.

### 3.2 Timing of the change (post hoc: these fits were designed after seeing the data)

A flat-ramp-flat model (straight line before, linear ramp, straight line after) was fitted to each channel over 60 to 200 s (`s3_event.py`, `s3_ramp_fits.csv`):

| Channel | Ramp start (s) | Ramp end (s) | Midpoint (s) | Change across ramp |
|---|---|---|---|---|
| 703.4 | 101.0 | 132.7 | 116.9 | -19 % |
| 685.3 | 102.7 | 133.0 | 117.9 | -16 % |
| 387.2 | 102.6 | 132.3 | 117.4 | +61 % |
| 451.0 | 112.9 | 139.7 | 126.3 | -14 % |
| 336.9 | 102.6 | 115.5 | 109.0 | +12 %, then slowly decays |
| 439.4 | 101.4 | 112.8 | 107.1 | +12 %, then decays below its start |

The fit standard errors on the start and end times are 0.2 to 0.9 s, but these understate the real uncertainty because the true shape is not a perfect ramp: the first sign of the 387.2 rise is at 98 s (first departure from its 60 to 90 s trend by more than 4 standard deviations), and the signals are not fully flat until about 140 s.

- **Established:** one change, with the three main channels agreeing on start 101 to 103 s, end 132 to 133 s, midpoint 117 to 118 s.
- **Best statement with uncertainty:** clearing began at 98 to 103 s, was half complete at 117 s (plus or minus 2 s), and was complete at 133 to 140 s.
- Median levels at 70 to 90 s against 150 to 170 s (`s3_levels.csv`): 703.4 -26 %, 685.3 -22 %, 387.2 +63 %, 451.0 -23 %, 336.9 +13 %, 420.0 -14 %, 750.6 (argon) -11 %, 706.9 (argon) -13 %. The argon channels fell too because the whole plasma was still dimming slowly from start-up (section 7); dividing by argon gives 703.4/706.9 -15 % and 685.3/750.6 -12 %.

### 3.3 Why the ramp takes about 32 to 40 s: across-wafer non-uniformity

The wafer does not clear everywhere at once. The 9 Dec after-map gave 69.1 to 84.5 nm left (mean 76.6 nm), a spread of 20 % of the mean. The optical signal comes from the whole wafer, so the ramp start corresponds to the first area clearing and the ramp end to the last area. Ramp length divided by midpoint is 27 % today (32 s of 117 s) and was 18 % in Session 1 (37 s of 207 s). Both are in line with a thickness-plus-rate spread of 10 to 15 % either side of the mean.

Not established: which part of the wafer cleared first. Today's after-map uses different spot positions from the 9 Dec map and reads the same everywhere, so it cannot be matched to the predicted clear times site by site. Thin regions outside the nine measured spots (the outer edge) may have cleared earlier than 98 s; a slow upward creep of the 387.2/703.4 ratio from about 30 s (about +10 % by 95 s) could be that, or could be start-up drift. Unverified.

### 3.4 Was there a second event? (the "chamber clock" alternative)

Between 150 and 298 s the largest change between adjacent 20 s averages was 2.0 % in any channel (387.2: 1.6 %, 703.4: 1.4 %). All channels drifted smoothly downward by 2 to 8 % over that 148 s. There is no step, ramp or reversal at 189 to 226 s (Session 1 timing on the ICP clock), at 217 to 260 s (RF-energy clock) or at 234 to 277 s (gas-on clock).

- **Established:** no second event to 300 s.
- **Not covered:** a clock based on total plasma-on time including Session 1's bias-only phase would fall at 355 to 398 s, beyond the end of the run. That clock cannot explain why a change appeared at 117 s today, so it does not rescue the alternative.

### 3.5 The control: same wafer, same recipe, oxide not cleared (Session 2)

Over 105 to 118 s, relative to each run's own 60 to 75 s level (`s3_extra.py`):

| Channel | Session 2 (about 85 nm still left at that moment) | Session 3 (clearing) |
|---|---|---|
| 387.2 | -11.7 % | +22.5 % |
| 703.4 | +2.4 % | -11.5 % |
| 685.3 | +4.4 % | -8.2 % |
| 336.9 | -3.0 % | +15.8 % |

The channels move in opposite directions in the two runs at the same time on the clock (figure 2). Session 2 ended at 120 s, so it is a control for the first half of today's ramp only.

### 3.6 The F20 after-map

| Spot | Reading | Fit score |
|---|---|---|
| Middle | 10.16 nm | 0.995 |
| Top, D1, Right, D2, Bottom, D3, Left, D4 | exactly 10 nm (all eight) | 0.917 to 0.979 |

- **Likely:** 10 nm is the lower search limit of the fit, and the readings are pinned there. Eight independent spots returning the same value to the last digit is not what a measurement does; the 9 Dec map of the same wafer varied by 15 nm. The middle value of 10.16 nm sits on the same limit. I could not confirm the limit from the F20 recipe settings (the image supplied is a redrawn map, not the F20 screen).
- **Established from the manufacturer:** the standard F20 is specified for 15 nm and thicker. A film of a few nanometres (native oxide, or fluorocarbon residue left by the plasma) is below what it can resolve.
- **So:** the map says "at or below the floor everywhere", which is consistent with a cleared wafer and with the OES, but it does not prove zero oxide and it is not a thickness. No bare-silicon reference reading or wafer colour photo was reported for today; either would make this firmer.
- The lower fit scores away from the centre mean the "10 nm oxide on silicon" model fits worse there. Possible reasons: a surface residue, roughened silicon, or the true film being thinner than the limit. Unverified.

**Conclusion on "did it clear": established by the OES (pre-registered rule passed; change occurred once; timing scaled with thickness), and consistent with the F20. The remaining gap is direct proof of bare silicon at each spot.**

## 4. Etch rate, and whether the Session 1 event was the clear

Numbers recomputed from the map files and the fits (`s3_extra.py`):

| Run | Oxide at start | Clear time used | Average rate |
|---|---|---|---|
| Session 2 (not cleared) | 167.0 nm | 90.4 nm removed in 120 to 123 s | 44.1 to 45.2 nm/min |
| Session 3 | 76.6 nm mean (69.1 to 84.5) | midpoint 117 s (ramp 101 to 133 s) | 39.3 nm/min (thinnest site / ramp start 41.0; thickest site / ramp end 38.1) |
| Session 1 | 148.6 nm (145 to 152) | midpoint 207.5 s (ramp 189 to 226 s; my re-fit gives 188 to 229 s) | 43.0 nm/min (41.9 to 44.0 over the thickness range) |
| W2, both runs added | 167.0 nm | 120 + 117 s | 42.3 nm/min |

- **Established:** today's clear was later than the 9 Dec rate predicted. The prediction was a mean clear at 102 s (sites 91 to 119 s); the observed midpoint was 117 s and the observed span 98 to 140 s. That is 15 s late at the midpoint.
- **A start-up delay that every run shares does not explain it (checked).** Session 2 had the same start-up, so any such delay is already inside its 45.2 nm/min average. If Session 2 is given a dead time d and the steady rate recomputed, the predicted clear today is d + 76.6 x (120 - d) / 90.4 seconds: 104 s for d = 15 s and 105 s for d = 20 s, against 102 s with no delay. That moves the prediction 2 to 3 s, not 15. Conversely, the straight line through the Session 1 and Session 3 points (47.7 nm/min with a 21 s offset) predicts only 79 nm removed in Session 2's 120 s, against 90.4 nm measured. No single "rate plus fixed delay" fits all three runs.
- **Three explanations survive, and these data cannot separate them:**
  1. The rate was about 13 % lower on the day (39 instead of 45 nm/min). Pressure was 8.4 mTorr against 7.3 mTorr, the chamber had been pumped for 21 h, and wall condition differed.
  2. A delay specific to this surface: W2 had already been etched once and then stored for eight days, so it may have carried a fluorocarbon or oxidised layer that had to be removed first.
  3. The 9 Dec "before" thickness is in error: it is eight days old, one fit score was poor (0.795) and the others were not reported. An error of about 10 nm (13 %) would account for all of it.
- Also unquantified: the optical midpoint weights area, not the nine measured spots.
- **Working number:** 39 to 45 nm/min average for B1 across three runs, or "clear time in seconds is about 1.3 to 1.5 times the thickness in nanometres" for films of 75 to 170 nm.

**Was the Session 1 event the clear? Established, as far as three runs can establish it:**
- The change came at 207 s for 148.6 nm and at 117 s for 76.6 nm. Time ratio 0.56, thickness ratio 0.52 (figure 4).
- The same channels moved the same way by similar amounts: 703.4 -22 % then, -19 % now across the ramp; 387.2 +65 % then, +61 % now; 336.9 and 439.4 each show the same short +11 to 13 % bump at the start of the ramp in both runs.
- With oxide still present (Session 2) there was no such change.
- With the oxide gone (150 to 300 s today) there was no such change at the Session 1 time.
- Consequence for Session 1: its rate was about 43 nm/min, inside the earlier 23 to 47 range and near the top of it, which means the 166 s bias-only phase removed little oxide.

Caveat on n: this is two clears and one non-clear, on two wafers, over three days. It is enough to drop the "chamber clock" explanation. It is not enough to quote the rate to better than about 10 %.

## 5. Which signals are usable for an endpoint

All numbers are for Session 3 unless stated (`s3_levels.csv`, `s3_rule_log.txt`). "Step / noise" is the change across the clear divided by the 0.5 s sample noise.

| Signal | Change at clear | Step / noise | Behaviour with no clear (Session 2) | Verdict |
|---|---|---|---|---|
| 387.2 raw | +63 % | 90 | falls steadily | Strong. Size depends on something not yet identified (section 6) |
| 703.4 raw | -26 % | 26 | rises slowly | Usable, but start-up alone drops it 40 % in the first minute |
| 685.3 raw | -22 % | 17 | rises slowly | Same as 703.4, noisier |
| 703.4 minus 700.6 (line minus local background) | -31 % | 18 | not checked | Shows the fluorine line itself fell more than the raw window |
| 703.4 / 706.9 (fluorine / argon) | -15 % | 12 | rises (0.65 to 0.70) | Weak in Session 3; was -23 % in Session 1 |
| **387.2 / 703.4** | **+120 %** (+116 % in Session 1) | **114** | falls slowly; largest rise above its running minimum 1.3 % (armed at 45 s) | **Best available on all three runs** |
| 387.2 / 451.0 | +111 % | 146 | largest false rise 16 % | Very flat after the clear (drift -0.3 % in 130 s), but 451 nm was not recorded in Session 1 |
| 451.0 raw, or 451.0 / 750.6 | -23 % raw, -13 % ratio | 29 to 62 | falls 16 % in the same interval with no clear; false excursion 28 % | **Not usable alone.** It drifts as much without a clear as it steps with one |
| 420.0, 750.6, 706.9 | -11 to -14 % | | | Argon-type; these are the reference, not the signal |
| 656.5, 700.6 | -18 to -20 % | 9 to 20 | | No line under these windows (section 6); they follow the background |

Why a ratio of two channels that move in opposite directions is the right choice here: brightness changes that affect every channel together (start-up dimming, pressure, window) cancel, and the two real changes add.

## 6. What the channel windows actually sit on (first full spectrum)

Method (`s3_spectrum.py`, figure 6): the wavelength scale was checked against nine strong argon lines. They appear 0.22 nm low on average (SD 0.14 nm) and are about 3 nm wide (full width at half maximum). The channel windows average 7 pixels, about 2 nm. With 3 nm resolution, lines closer than about 3 nm are not separated. The spectrum is from t = 54 s, before the clear.

| Channel name in the software | Window | What is there at 54 s | Confidence |
|---|---|---|---|
| Ar 1 reference | 750.6 | Argon 750.4 (with 751.5 unresolved), the strongest red line | Established |
| Ar | 706.9 | Argon 706.7 | Established |
| F 1 emission | 703.4 | A small peak at 702.9 (about 703.1 after the 0.22 nm correction) on the wing of argon 706.7. Two catalogue lines lie there: fluorine 703.75 and a weak argon line at 703.03, and the position alone slightly favours the argon one. The behaviour favours fluorine: with the local background (700.6) subtracted it fell 31 % at the clear, against 11 to 13 % for the argon channels, and it moves with 685.3 | Likely fluorine on behaviour; position ambiguous. Check with the before/after spectra |
| F-2 | 685.3 | The short-wavelength shoulder of a blended peak at 687.0 (fluorine 685.6, 687.0, 690.2; argon 687.1 also lies there) | Likely mostly fluorine, blended |
| OH-related | 336.9 | Nitrogen (N2) 337.1. The companion N2 bands at 315.9, 357.7, 371.1, 375.5 and 380.5 are all present | Established as N2, not OH |
| H-alpha | 656.5 | No peak. It sits in a dip between features at 654.0 and 660.4. No hydrogen line at 54 s | Established: not H at 54 s. Hydrogen may contribute in the first few seconds only |
| H-beta | 700.6 | The valley between argon 696.5 and the 703 peak. Hydrogen beta is at 486.1, nowhere near | Established: a background window |
| CO-related1 | 297.7 | A weak band peaking at 296.7; both N2 and CO have a band at 297.7 | Unresolved |
| SiF candidate | 439.4 | No peak; a falling slope between 433.7 and 451.5 | No evidence of SiF at 54 s |
| CO-related2 | 451.0 | A strong peak at 451.5. Argon 451.07 and CO 451.1 coincide | Unresolved mixture. It falls at the clear more than argon does, so part of it behaves like an etch product |
| CH-related | 387.2 | **No peak.** A smooth slope between N2 380.5 and a weak feature at 390.6 | Whatever rises here at the clear is not visible yet at 54 s |
| Ar/Siox | 420.0 | The strongest peak in the spectrum (argon 420.07 / 419.83 is the catalogue match, with the other blue argon lines at 416, 426 to 427, 433 present) | Likely argon |

Other points from the spectrum:
- **Nitrogen is present in a plasma that is fed no nitrogen.** The N2 band series is clear. The source is unknown: an air leak, the nitrogen vent line, or gas released from the walls. The 9 Dec leak-up test (about 0.2 sccm per 20 L of assumed volume) is the right size to matter.
- Fluorine lines elsewhere are weak but present (720.1, 731.3 nm), which supports reading the 703 and 687 features as fluorine.
- A regular series of weaker peaks from 470 to 660 nm is only partly identified (CO bands at 483, 520 and 561 nm match; several others do not match my list). Unverified.
- 420.0 nm peaked at 26,443 counts at 54 s and reached about 62,900 at ignition, close to the 65,535 ceiling, as in Session 2.

**What rises at 387.2 nm? Not identified.** What the data do say:
- It is not nitrogen alone. The N2 bands at 337.1 and 380.5 nm come from the same upper level, so they must rise and fall together. 336.9 rose 13 %; 387.2 rose 63 %. Something else must be contributing.
- The CN radical has its strongest band at 388.3 nm with heads at 387.1 and 386.2 nm, exactly on this window. CN needs carbon (from CF4) and nitrogen (present, see above). CN at 387 nm is widely used as an endpoint line in fluorocarbon etching of nitrogen-containing films. This is the leading candidate. It is **unverified**: no spectrum after the clear exists, and I found no source describing a CN rise at an oxide-to-silicon endpoint specifically.
- Silicon-containing emitters are the alternative. No silicon or SiF feature is visible at 54 s, but none would be expected before the silicon is exposed.

## 7. Why the signals behaved as they did

**Fluorine falls at the clear (likely; standard mechanism, direction as predicted in the Session 1 audit).** Fluorine atoms etch bare silicon readily without help; they etch oxide much more slowly and mainly where ions strike. While oxide covers the wafer the wafer uses little atomic fluorine. Once silicon is exposed the wafer becomes a strong sink for fluorine, so the amount of free fluorine in the plasma drops. This is the "loading effect": more exposed etchable area, less free etchant. The fluorine/argon ratios also fell (-15 %, -12 %), which says the fall is in the fluorine itself and not only in overall brightness. The fall, measured after subtracting the local background, was about 30 %.

**The CO-type channel falls (likely).** The oxygen in CO comes from the oxide. When the oxide is gone the oxygen supply stops. A fall of the 451 nm CO emission is a textbook oxide endpoint. Here the 451.0 window dropped 23 % raw and 13 % relative to argon, and it changed 10 s later and more slowly than fluorine (ramp 113 to 140 s), as expected for a product that has to be pumped away. Because argon 451.07 shares the window, the true CO change is larger than these figures.

**387.2 rises (mechanism unverified).** If the emitter is CN, a plausible reason is that oxygen from the oxide had been removing carbon (as CO) and CN precursors; when the oxygen supply stops, more carbon is available to form CN. If the emitter contains silicon, it rises because silicon etch products appear. A before-and-after spectrum separates these.

**Nitrogen 336.9 rises 13 % and argon changes little (partly understood).** Published electrical measurements on CF4/Ar etching of oxide on silicon show that the plasma itself changes at endpoint: ion current rises and the electron energy distribution shifts, attributed to oxygen-containing etch products leaving the gas. A shift of that kind changes how strongly each species is excited, and can move N2 and argon by different amounts. This is offered as the reason; it was not measured here.

**The short bumps in 336.9 and 439.4 (unexplained).** Both rise about 12 % over the first 11 to 15 s of the ramp and then decay. The same thing happened in Session 1 (ramps of 12 to 15 s, +11 to 13 %). It is reproducible and tied to the start of clearing. I have no supported explanation.

**Everything dims over the first minute (unverified cause).** Argon 750.6 fell from about 43,000 counts at 3 to 8 s to 21,400 at 60 to 75 s (Session 2: 30,900 to 22,000; Session 1, which had a bias-only pre-phase: flat at 17,200). Flows, pressure and match positions were steady, so this is the plasma or its surroundings settling: wall surfaces being coated or cleaned, adsorbed water leaving (the 656.5 window drops fastest, within 10 s), or real delivered power changing while the log shows only the setpoint. Chamber-wall condition is known to change radical densities and etch rates in fluorocarbon plasmas. Practical consequences: nothing in the first 45 to 60 s can be used for endpoint, and absolute counts cannot be compared between days.

**Slow decline after the clear (likely drift).** From 150 to 298 s all channels fell 2 to 8 % while the pressure reading rose from 8.5 to 9.3 mTorr. Silicon was being etched throughout (167 to 199 s of exposure). No conclusion drawn.

## 8. Anything anomalous?

| Item | Finding | Status |
|---|---|---|
| Flows | Flat to 0.1 % during the plasma (pressure control off, as intended) | Established, normal |
| MFC01 reading with its valve closed | At 11:07:28 MFC01 read 72, 45, 19, 8 sccm over four seconds with VE01 closed and no change in chamber pressure. Overnight, 11 isolated one-second readings of 1.3 sccm on MFC01 (and 0.19 sccm on MFC04) | The 11:07 burst is what filling the line between the flow controller and the closed valve looks like, for example when the manifold handle was opened; unverified. The overnight single samples are sensor blips. Neither affects the run |
| Pressure | 1.2 mTorr higher than Session 2 in the first 120 s; rose a further 0.9 mTorr during the run | Reading established. Real or gauge: unresolved (the gauge wanders 1 mTorr by itself). A real rise could come from the wafer or chamber warming, or from GV1 |
| Pressure at the clear | No step: 8.42 mTorr at 90 to 120 s, 8.46 at 120 to 150 s | Established |
| Matching networks | One step each at ignition, then fixed for 300 s. No movement at the clear | Established (resolution is 1 % of travel, so small moves are invisible) |
| RF power | Forward equals setpoint, reflected equals zero, always | Not a measurement. Delivered power unknown |
| Start-up brightness | Argon twice as bright at ignition as 60 s later; brighter than Session 2 at ignition | Established; cause unverified (section 7) |
| Nitrogen emission | Strong N2 bands with no nitrogen feed | Established; source unknown |
| 420 nm near ceiling at ignition | About 62,900 of 65,535 | Established; no decision uses it |
| Base pressure before gas | 4.0e-5 Torr and still falling | Lower than Session 1 (9.7e-5) and Session 2 (about 1e-4) after a 21 h pump |
| Dark level after the run | Within 35 counts of zero on all channels (60 s export at 11:27:52) | Established, normal |
| GAS FLOW alarms 11:27:51, 11:35:22, 11:37:26; DOOR 11:44:51 | Match the end of the run, the ends of the two purges, and the vent | Normal |

Different from earlier runs and worth remembering when comparing: the chamber had been pumped for 21 h (drier walls); W2 had been etched once and then stored for eight days; pressure was higher than Session 2.

## 9. Pump-down (12-16 into 12-17) compared with 12-02

Method: `s3_pumpdown.py`, figure 5. "Process Pressure" (PRES2) reads 9.999 Torr when vented and cannot display below 5.0e-4 Torr. "Vacuum Pressure" (PRES1) is only live while the gauge isolation valve is open. Time zero is the pump contactor switching on.

Minutes from mechanical pump start to stay below each level:

| Level (Torr) | Gauge | 12-02 | 12-16 |
|---|---|---|---|
| 1 | Process Pressure, mechanical pump only | 0.6 | 0.6 |
| 0.1 | same | 0.9 | 0.9 |
| 2e-2 | same | 2.0 | 1.9 |
| 1e-2 | same | 3.3 | 4.2 |
| 5e-3 | same | 10.1 | 14.9 |
| 3e-3 | same | 16.5 | 22.7 |
| 2e-3 | same | 21.5 | 42.8 |
| 1e-3 | same | **28.0** | **never (72 min on the mechanical pump)** |
| Turbo takes over (reading collapses to the 5e-4 floor) | | 32.0 | 72.8 |
| 3e-4 | Vacuum Pressure | 42.5 (10.5 min after turbo) | 80.7 (7.9 min after turbo) |
| 1e-4 | Vacuum Pressure | 61.1 | gauge closed before then |

12-09: no log exists. The notes give a pump start near 10:17, the Process Pressure floor near 11:00 and 1e-4 Torr at about 11:29 (about 72 min), with the start time approximate. That is roughly 10 min slower than 12-02 overall, and it cannot be split into stages.

Overnight and base pressure:
- Process Pressure read exactly 5.0e-4 Torr (its floor) from 18:18 on 12-16 until gas-on. It carries no information overnight.
- Vacuum Pressure was isolated all night, so **the overnight base pressure was not recorded.**
- When the gauge was opened at 11:09 on 12-17 it fell below 1e-4 Torr in 3.5 min and reached 4.0e-5 Torr at 11:20, still falling about 10 %/min. So the base after 20.9 h was **4.0e-5 Torr or lower**. For comparison, 12-02 reached 9.7e-5 after 62 min.

Do the logs support "the mechanical-pump stage is getting slower"?

- **Yes, as a reading (established).** The first two minutes (down to 2e-2 Torr) are identical on the two days, so the pump's bulk speed is unchanged. The difference is entirely in the tail: on 12-16 the reading flattened at 2.1 to 2.3e-3 Torr from 30 min onward and was, if anything, creeping up (2.15, 2.26, 2.30e-3 over three successive periods) when the turbo was started at 72.8 min. On 12-02 it passed 1e-3 at 28 min.
- **The turbo stage was not slower (established).** After changeover, 3e-4 Torr took 7.9 min on 12-16 against 10.5 min on 12-02. A large leak would show here too, and does not.

Can the gauges actually resolve this? **Only partly.**
- Process Pressure is a gauge with a 10 Torr ceiling. 1e-3 Torr is one ten-thousandth of its range. Manufacturers of this type of gauge warn that the zero drifts with temperature and that the drift matters most at the bottom of the range.
- Direct evidence of a zero error on 12-16: with both gauges live at 15:45 to 15:48 under the turbo, Vacuum Pressure read 4.5e-4 falling to 2.4e-4 Torr while Process Pressure read 7.4e-4 **rising** to 9.2e-4. Process Pressure then climbed to 1.2 to 1.35e-3 Torr (10-minute averages, peaks to 2e-3) for the next 40 minutes and did not settle onto its floor until 18:18, all with the turbo running. Unless GV1 was partly closed in that period (not recorded), that is a zero offset of roughly +0.5 to +1 mTorr that took hours to decay.
- On 12-02 the same gauge sat on its floor under the turbo, so its zero was at or below true zero that day. A negative offset would be hidden by the floor.
- **Consequence:** a difference of about 1 mTorr between days at the 1 to 2 mTorr level is within what this gauge's zero can do. "Time to below 1e-3 Torr on the mechanical pump" is not a reliable measure. The slower passage through 5e-3 Torr (14.9 against 10.1 min) is less sensitive to a 1 mTorr offset and still shows a slowdown: allowing a full +1 mTorr offset on 12-16, the fair comparison is 12-02 reaching 4e-3 at 12.4 min against 12-16 reading 5e-3 at 14.9 min. So **some real slowing in the 3 to 15 minute range is likely, and the "never reached 1e-3" part is at least partly the gauge.**

What could and could not explain a real slowdown:

| Candidate | For | Against / limits |
|---|---|---|
| Water and other vapour coming off the walls and the wafer | The chamber had been vented and opened; pump-down tails of this shape are usually vapour. A drier chamber on 12-17 (after 21 h) gave the best base pressure so far | A vapour tail keeps falling; on 12-16 the reading was flat or rising for 40 min |
| Mechanical pump near its limit (oil condition, water in the oil, gas ballast setting) | Two-stage rotary pumps bottom out around 1e-3 Torr, so the reading is being taken right at the pump's limit, where small changes in oil condition move the plateau. Condensed water in the oil is a known cause of slow recovery | No foreline gauge, no record of oil level or ballast setting |
| A leak or steady gas source | The 9 Dec leak-up rate (1.27e-4 Torr/s with the chamber isolated) would hold a mechanical pump with an effective speed near 1 L/s at about 2e-3 Torr, the level of the plateau. Nitrogen bands are seen in a plasma with no nitrogen feed | Needs an assumed volume and pump speed. The turbo stage shows no penalty. A leak cannot be told from steady outgassing by a pressure reading alone |
| Gauge zero drift | Shown directly on 12-16 (above) | Cannot account for the slower 5e-3 crossing by itself |

Not determinable from these logs: which of these it is. Two cheap tests would separate them (section 11, items 6 and 7).

## 10. A causal, real-time rule and how it would have fired

"Causal" means it uses only samples already received: a trailing average and a running minimum. Nothing looks ahead.

Proposed rule (thresholds chosen after seeing all three runs; see the honesty note below):

1. Compute R = (387.2 counts) / (703.4 counts) for each sample. Smooth with a 5 s trailing mean.
2. Ignore everything before 45 s after ICP on.
3. From 45 s onward keep the lowest smoothed R seen so far (the running minimum).
4. **START flag** ("clearing has started"): R is at least 30 % above the running minimum for 5 s in a row.
5. **DONE flag** ("cleared everywhere"): after START, R has changed by less than 3 % over the last 10 s, for 5 s in a row.
6. Stop the etch at DONE, or at START plus a fixed over-etch time chosen for the application.

Replay (`s3_rule.py`, `s3_rule_replay.csv`), times in seconds after ICP on:

| Run | Optical ramp (fit) | START | START relative to ramp start / end | DONE | DONE after ramp end |
|---|---|---|---|---|---|
| Session 1 (148.6 nm) | 189 to 226 | 207 to 207.5 | +18 / -19 | 244.5 to 246 | +18 to +20 |
| Session 2 (168 nm, stopped at 120 s, not cleared) | none | no flag | | no flag | |
| Session 3 (about 77 nm) | 101 to 133 | 115.5 | +14.5 / -17.5 | 153 to 154.5 | +20 to +21.5 |

Reading the table: START comes roughly halfway through the clear, when about half the wafer area is open. DONE comes about 20 s after the last area clears, so it carries about 20 s of built-in over-etch. Both flags behaved the same way in the two runs that cleared.

Robustness (`s3_rule_sensitivity.csv`): arming at 20, 30, 45 or 60 s, smoothing of 3, 5 or 10 s and thresholds from 15 % to 50 % all give no flag on Session 2 and keep START within 201 to 216 s on Session 1 and 108 to 125 s on Session 3. Before the clear, R wandered above its running minimum by at most 3.4 % (Session 1), 1.3 % (Session 2, armed at 45 s; 7 % if armed at 20 s) and 10 to 13 % (Session 3). At the clear it rose 124 to 140 %. A 30 % threshold sits well clear of both.

How the pre-registered two-channel rule compares: on Session 3 it became true at 118.0 s and was confirmed at 148.0 s because of its 30 s hold. It works but needs the operator to note a 70 s reference, and it reacts later.

Alternatives replayed: 703.4/706.9 falling by 8 to 12 % from its running maximum also flags both clears (START at 118.5 to 124.5 s today) and not Session 2. It works, and it does not depend on the unidentified 387.2 signal, but its step is five times smaller (25 % in the rule's terms today against 130 % for the main ratio; false wander 1.8 % in Session 2). It is the natural backup. 451-based ratios fail (section 5).

Honesty about what this is:
- **n = 2 positives and 1 negative, and the negative only runs to 120 s.** The thresholds were picked with all three runs in view. Session 3 is out-of-sample only for the pre-registered rule of section 3.1, not for this one.
- Session 1 had a different start (bias-only phase, flows drifting up 20 %), so the two positives are not repeats of one condition.
- **Thin films cannot be endpointed this way yet.** The rule is blind for the first 45 s and needs the ramp to begin after start-up has settled. With today's numbers that means a film that starts clearing no earlier than about 60 s, roughly 40 to 45 nm or more at this rate. Today's 77 nm film only just qualified: the first rise came at 98 s.
- The 387.2 signal is unidentified. If it is CN, its size depends on how much nitrogen is leaking into the chamber, which is not controlled. It was +65 % and +61 % on two days three weeks apart, which is encouraging, but a tighter chamber could shrink it. The fluorine fall does not depend on nitrogen and is the safer half of the ratio.
- Not tested: photoresist on the wafer (the target application), partial oxide coverage, other pressures or powers, and whether PLASMICON's "Wait For" step can act on a custom channel or a ratio at all.

## 11. What the next run should test (in priority order)

1. **A fresh oxide wafer etched through, with the clear time predicted in writing first.** Before-map on the day with fit scores, a bare-silicon reference in the same sitting, then B1 with the process step at about 5:30. For 168 nm the predicted midpoint is 223 s at 45 nm/min and 258 s at 39 nm/min. A fresh wafer has no re-etched surface and a same-day thickness map, so it tests whether today's lateness belonged to W2 (re-etch, old map) or is ordinary run-to-run rate variation: near 223 s points to W2, near 258 s points to the rate. It also gives a third positive case for the rule, which is now fixed in advance. Apply the section 10 rule exactly as written, and score it before looking at anything else.
2. **Two full-spectrum snapshots: one at about 60 to 80 s and one about 60 s after the change is over.** Today showed snapshots do not disturb the logs. Subtracting the two settles whether the 703 nm feature is fluorine or argon (a fluorine line shrinks relative to argon 706.7 after the clear; an argon line does not) and shows what rises at 387.2 nm (CN would show a band peaking at 388 nm with weaker companions near 359 and 421 nm; silicon would show at 288 and 252 nm; SiF near 437 to 443 nm) and what the CO-type channels really are.
3. **Stop the next clear early on purpose, or keep the over-etch short.** Today the silicon was etched for 167 to 199 s after clearing and the F20 could say nothing. Stopping at DONE (or within about 20 s of the change finishing) and then looking at the wafer tests whether the rule leaves the wafer clear without a long over-etch.
4. **Make the "is it clear" check independent of the F20 floor:** photograph the wafer colour before and after in the same light, measure a bare-silicon wafer in the same F20 sitting, and note the lower thickness limit set in the F20 recipe.
5. **Photograph the Biasing screen (DC bias) before and after the change.** Published work says the electrical state changes at endpoint; DC bias is the only electrical reading this tool offers and it is not logged.
6. **Pump-down, each session:** write the mechanical pump start time (already standing practice) and note the Process Pressure reading at 10, 20 and 30 min. Once under the turbo with Vacuum Pressure below 1e-4 Torr, note what Process Pressure reads: anything other than its floor is the zero offset that day.
7. **A repeatable rate-of-rise check** in place of "time to 1e-3": at a fixed point each session (for example with Vacuum Pressure at 1e-4 Torr), close GV1 for 30 s and log the Vacuum Pressure slope, as on 12-09 (1.27e-4 Torr/s). A rising slope from session to session means more gas entering (leak or outgassing); a steady slope with a slower mechanical stage points to the pump or the gauge. Valve operations follow the SOP; this is the same test already done once on 12-09.
8. Lower priority: a bare-silicon wafer run from the start (shows the start-up transient with no oxide at all, and whether the ratio rule false-fires), and set GV1 to the same pressure as the run being compared (7.3 or 8.4 mTorr; pick one and keep it).

## 12. Established, likely, unverified

**Established (from today's data)**
- One optical change, 101 to 133 s (first sign 98 s, fully flat by about 140 s), midpoint 117 s; none later, to 300 s.
- The pre-registered detection rule was satisfied (true from 118 s, confirmed at 148 s, held to the end).
- The change has the same signature as the Session 1 event and arrived earlier in proportion to the thinner oxide.
- Flows flat; no pressure step or match movement at the change; RF power columns are setpoint echoes.
- Snapshots do not disturb the OES logs.
- "OH-related" 336.9 is nitrogen; "H-alpha" 656.5 and "H-beta" 700.6 sit on no line at 54 s; 387.2 has no peak before the clear.
- 12-16 mechanical-stage reading stalled near 2e-3 Torr; turbo stage normal; Process Pressure showed a positive zero error that day.

**Likely**
- W2 is cleared of oxide everywhere (OES plus F20 at its floor).
- The Session 1 event was the oxide clear, with a rate of about 43 nm/min.
- B1 average rate 39 to 45 nm/min.
- Fluorine falls because exposed silicon consumes it; the CO-type signal falls because the oxygen supply ends.
- The 703.4 and 685.3 windows are mainly fluorine; 420.0 is mainly argon.
- 10 nm in the F20 map is a fit limit.
- Part of the pump-down slowdown is real (3 to 15 min range) and part is the gauge.

**Unverified**
- Identity of the 387.2 nm emitter (CN is the leading candidate) and why it rises.
- Whether today's 15 s lateness is a lower rate on the day, a slow start on the re-etched and stored surface, or an error in the 9 Dec thickness.
- Cause of the first-minute dimming, of the 336.9 / 439.4 bumps, and of the slow pressure rise.
- Source of the nitrogen.
- Cause of the slower mechanical-pump stage.
- Whether the endpoint rule works on a fourth run, on thinner films, or with photoresist present.
- Depth of silicon removed today.

## 13. Earlier claims checked against the data

| Earlier claim | Check | Result |
|---|---|---|
| Session 1 event at 188 to 226 s | Re-fitted with the same model used today | 188 to 229 s depending on channel (703.4: 188 to 221; 387.2: 193 to 229). Agrees |
| Session 1 event size: fluorine about -20 %, 387.2 +61 to 67 % | Re-fitted | 703.4 -22 %, 685.3 -19 %, 387.2 +65 %. Agrees |
| Session 2 rate 45.6 nm/min (five sites), 45.2 (nine sites) | Recomputed from the map file | 90.4 nm over nine sites in 120 to 123 s: 44.1 to 45.2. Agrees with the 16 Dec review |
| Predicted clear 101 s (91 to 119 s) | Compared with today | Observed midpoint 117 s, span 98 to 140 s. **About 15 s late** |
| "Expect the clear to be smeared over about 30 to 40 s" | Today's ramp | 32 s (fit), about 40 s onset to flat. Agrees |
| Session 2 pressure 7.27 mTorr | Recomputed from the graph export | 7.27, SD 0.33. Agrees |
| "In plain CF4, F should fall or stay flat at clear" | Today | Fell 26 % raw, about 30 % background-subtracted. Agrees |
| "Blue channels barely respond to the event" | Today | 420.0 fell 14 % (argon fell 11 %); 439.4 bumps +12 % then decays. Agrees: no usable step |
| "451/420 comparison is not worth a slot" | Today | 451.0 does fall more than 420.0 at the clear (-23 % against -14 %), but it also falls without a clear. Agrees that it is not a usable endpoint |
| "Rule A (703.4/706.9 with a 30 to 60 s baseline) will call late or not at all" | Today (10 % below the 30 to 60 s median, 5 s mean) | Baseline 0.606, cutoff 0.545; the ratio rose to 0.69 before the clear and only came down to 0.556 after it (8.3 % below baseline). **Rule A would not have fired.** Agrees |
| "The PLASMICON OES graph has no data for the fluorine channels" (12-09) | Today's PLASMICON log | Both fluorine channels are fully populated in the DATALOG today. The 12-09 problem did not recur in the log file |
| Channel names "OH-related", "H-alpha", "H-beta", "CH-related", "SiF candidate" | Full spectrum | The names do not describe what is under the windows (section 6). Keep the names (the software requires it) but use the wavelength map |
| "0.0 nm on the F20 means below about 15 nm, not clear" | Manufacturer's range, today's map | Agrees; today's floor value is 10 nm, not 0.0, so the fit limit setting differs from the earlier measurement |
| Pump-down 12-02: 28 min to 1 mTorr, turbo at 32 min, 3e-4 at 42.5 min, 1e-4 at 61 min | Recomputed from the log | 28.0, 32.0, 42.5, 61.1 min. Agrees |

## 14. Figures

- `fig1_S3_event.png`: five channels through the run, with the predicted window, the measured change and the Session 1 window.
- `fig2_S2_vs_S3_same_wafer.png`: 387.2 and 703.4 for Sessions 2 and 3 on the same axes.
- `fig3_endpoint_ratio_three_runs.png`: the 387.2/703.4 ratio for all three runs with the rule's flags.
- `fig4_clear_time_vs_thickness.png`: time of the change against starting oxide thickness.
- `fig5_pumpdown_1202_vs_1216.png`: pump-down curves, both gauges, both days.
- `fig6_spectrum_and_channel_windows.png`: the full spectrum with the 12 logged windows marked.

## 15. Files in this folder

| File | What it is |
|---|---|
| `S3_ANALYSIS.md` | This report |
| `s3load.py` | Loaders for the DATALOG, OES disk log, Trend export and snapshot |
| `s3_event.py`, `s3_event_log.txt` | Timeline, pre-registered test, ramp fits, levels, late-window check |
| `s3_extra.py`, `s3_extra_log.txt` | Session 1 re-fit, onset times, matched Session 2 comparison, rate arithmetic |
| `s3_rule.py`, `s3_rule_log.txt` | Endpoint-rule replay and sensitivity on all three runs |
| `s3_spectrum.py`, `s3_spectrum_log.txt` | Line identification on the full spectrum |
| `s3_pumpdown.py`, `s3_pumpdown_log.txt` | Pump-down comparison |
| `s3_figs.py` | Figures 1 to 4 and 6 (figure 5 is made by `s3_pumpdown.py`) |
| `s3_ramp_fits.csv`, `s3_levels.csv`, `s3_rule_replay.csv`, `s3_rule_sensitivity.csv`, `s3_spectrum_peaks.csv`, `s3_pumpdown_times.csv` | Tables behind the numbers above |

## 16. Sources

"How much read" is what was actually opened today. Wavelengths of atomic lines and molecular band heads (Ar, F, N2, CN, CO, SiF) are standard catalogue values (NIST Atomic Spectra Database; Pearse and Gaydon, *The Identification of Molecular Spectra*) entered from memory in `s3_spectrum.py`; neither catalogue was opened today, so individual values should be spot-checked before publication.

| Title | URL | How much read | What it supports here |
|---|---|---|---|
| C. J. Mogab, "The Loading Effect in Plasma Etching", J. Electrochem. Soc. 124, 1262 (1977) | https://www.bohrium.com/paper-details/the-loading-effect-in-plasma-etching/812079939661594626-4308 | Abstract and citation only (search result) | Etch rate and free etchant fall as the etchable area grows; basis for "fluorine falls when silicon is exposed" |
| D. L. Flamm, V. M. Donnelly, J. A. Mucha, "The reaction of fluorine atoms with silicon", J. Appl. Phys. 52, 3633 (1981); D. L. Flamm, C. J. Mogab, E. R. Sklaver, "Reaction of fluorine atoms with SiO2", J. Appl. Phys. 50, 6211 (1979) | https://scilit.net/publications/f8bc294f7c66ebaa0490b6657164cca5 | Bibliographic records only; content not read today | That fluorine atoms etch silicon much faster than oxide is stated here from general knowledge of these papers, not from reading them |
| US Patent 6,582,618, "Method of determining etch endpoint using principal components analysis of optical emission spectra" | https://patents.google.com/patent/US6582618B1/en | First third of the text, via an automated summary | CO forms from oxide oxygen; the CO peak at 451 nm decreases when the oxide is gone; products fall and reactants rise at endpoint |
| US Patent 7,427,519, "Method of detecting end point of plasma etching process" | https://patents.google.com/patent/US7427519B2/en | Automated summary of the full page | CN lines at 386.2, 387, 387.1, 388.3 nm and CO lines at 451.1, 483.5, 519.8 nm are used as endpoint lines in oxide/nitride stacks. It does not give a direction of change |
| Search-result snippets on CN at 387 nm (a process-monitoring report hosted at p2infohouse.org; US 7,767,926; EP 1 098 189) | https://p2infohouse.org/ref/31/30708.pdf | Snippets only; the document itself could not be opened | CN near 387 nm is a recognised endpoint wavelength in fluorocarbon and oxygen-free processes. Does not confirm a CN rise at an oxide-on-silicon endpoint |
| M. A. Sobolewski, "Origin of electrical signals for plasma etching endpoint detection", Appl. Phys. Lett. 99 (2011), NIST record | https://www.nist.gov/node/1197086 | Abstract | In CF4/Ar etching of SiO2 on Si, ion current and the electron energy distribution change at endpoint, attributed to oxygen-containing etch products in the gas |
| University cleanroom procedure, "SiO2 optical emission spectroscopy endpoint procedure" (CHF3/Ar, 704 / 750 nm) | https://wiki.nanofab.usc.edu/images/e/e2/OES_SOP.pdf | Text extracted and skimmed in full | Another facility uses fluorine 704 / argon 750 falling as the oxide-on-silicon signal, finds it weak (a few percent) and treats it as a monitor that must be calibrated against measured thickness |
| KLA Filmetrics F20 datasheet | https://kla.com/wp-content/uploads/Filmetrics_Datasheet_-_F20_Q8n.pdf | Search-result summary of the datasheet | Standard F20 thickness range starts at 15 nm (F20-UV: 1 nm) |
| MKS Baratron capacitance manometer selection and installation note, and product pages | https://www.mks.com/mam/celum/celum_assets/resources/BaratronSelectionInstallation-AppNote.pdf | Search-result summary | Zero shifts with temperature, matters most at the low end of range, must be checked routinely. Used as a general property of this gauge type; the tool's actual gauge model was not identified |
| Edwards, "Why gas ballast is important on oil-sealed rotary vane pumps"; Pfeiffer Vacuum, "Rotary vane vacuum pumps" | https://www.edwardsvacuum.com/en/knowledge/applications/why-gas-ballast-is-important-on-oil-sealed-rotary-vane-pumps and https://www.pfeiffer-vacuum.com/global/en/knowledge/vacuum-technology/vacuum-generation/rotary-vane-vacuum-pumps | Search-result summaries | Two-stage rotary pumps reach about 1e-3 hPa; water vapour and condensed water in the oil slow recovery to ultimate pressure; gas ballast raises ultimate pressure |
| M. Schaepkens et al., J. Vac. Sci. Technol. A (1998), reactor wall effects in fluorocarbon ICP; N. O'Neill and J. Singh, J. Appl. Phys. (1995), CF2 density and wall conditioning | https://researcher.ibm.com/publications/role-of-the-chamber-wall-in-low-pressure-high-density-etching-plasmas | Search-result summaries of abstracts | Wall temperature and wall deposits change radical densities and etch behaviour in fluorocarbon plasmas; background for the start-up transient. Not evidence for its cause here |
| Y. Lee et al., "Low-Temperature Plasma Diagnostics to Investigate the Process Window Shift in Plasma Etching of SiO2", Sensors 22, 6029 (2022) | https://pmc.ncbi.nlm.nih.gov/articles/PMC9413963/ | Automated summary of the full text | Wall-adsorbed fluorocarbon acts as a radical source and shifts the process; no OES data. Background only |
| Earlier project analyses: Session 1 audit, Session 2 analysis, 15 Dec audit, 16 Dec plan review, Session 3 lab sheet | in this repository | Session 2 analysis, 16 Dec review and the lab sheet read in full; the others consulted for specific numbers | Predictions, pre-registered criteria and earlier claims checked in section 13 |
