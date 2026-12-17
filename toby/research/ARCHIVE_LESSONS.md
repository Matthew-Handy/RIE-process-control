# Archive lessons: what last quarter established, and what it did not

Written 2026-12-01 for the Winter directed study. Nothing in `RIE_OES_SOP_Fall_Archive/` was changed to produce this file.

`ARCHIVE/` below means `C:/Users/lingtg/Desktop/NE490 RIE/RIE_OES_SOP_Fall_Archive/` (read-only).

## How to read the tags

Last quarter's main failure on paper was invented precision. Every claim here carries a tag so you can see where it comes from.

| Tag | Meaning |
|---|---|
| [measured] | Read directly from a raw data file or photo in the archive |
| [manual] | Stated in the tool manual or the OES Capture manual |
| [user-reported] | You told us; no file on disk backs it |
| [inferred] | A conclusion drawn from measured data; could be wrong |
| [archive-claim] | Asserted in an AI-drafted archive document, not backed by data |

Limits of this review: the archive only holds data from three dates (Sept 10, 14 and 17, 2026) and its files end Sept 27. Your later sessions (turbo failure, 10-channel success, the graph crash, the ~15 nm/min runs) are not on disk. One long archive document (the adversarial review) was read only in part.

## The verdict in six lines

1. No run was ever taken through the oxide with a thickness measurement before and after. So no OES channel has a known endpoint response. [measured: no such file exists]
2. No process record (pressure, flows, RF power, DC bias) was ever saved for any run. [measured]
3. The only etch rate with numbers behind it (7.65 nm/min) came from a different recipe than the baseline, in a plasma full of nitrogen. It cannot be compared with 12.7 or 15. [measured + inferred]
4. At the baseline recipe the plasma is dim. At last quarter's 100 ms exposure the fluorine and CO lines sat at noise level. [measured]
5. Several "facts" carried into this quarter are wrong: the 30-minute rolling CSV, the "PLASMICON logs" in the archive, and "custom channel names crash the data link". Section 5 lists them.
6. More than 25 AI-drafted analysis documents were written on top of three data sets. Treat their conclusions as hypotheses. Trust the raw files and the manuals.

## 1. What data actually exist

| Date | Run | Recipe | What was recorded | What is missing |
|---|---|---|---|---|
| Sept 14 | "Wafer 1" Run A (front, PR-patterned) | Believed baseline CF4/Ar; no photo or log proves it [archive-claim] | OES channel log `ARCHIVE/Wafer_1_data/RUN_1.csv`, plasma 15:01:26 to 15:55:17 [measured] | Recipe proof, thickness before and after, all process data |
| Sept 14 | "Wafer 1" Run B (back, blanket) | Same caveat | `RUN_2.csv`, `backside etch trend log.txt`, `backside_trend.txt`, one full spectrum `Mid Backside Run.csv`; plasma 16:36:36 to 17:06:28, 29.9 min [measured] | Same; starting oxide of 320 to 325 nm is recall only |
| Sept 17 | "Lab 3" Wafer 2 (front, blanket oxide) | `SiO2_etch_H2_30min`: Ar 4 / CF4 25 / H2 9 sccm, 30 mTorr with PID on, ICP 200 W, bias output not enabled [measured, photo `ARCHIVE/Lab 3/analysis_generated/IMG_5454.png`] | 4-channel PLASMICON graph export (60 min), 12-channel OES trend export (last 12 min), three full spectra; plasma 15:56:00 to 16:15:59, stopped by hand at 20 min [measured] | Filmetrics files (thickness values are user-reported), all process data |

`ARCHIVE/Lab 4/LAB4_PROCEDURE.md` is a plan. It is not a record of anything that was run.

## 2. What last quarter did establish

These are safe to build on.

- **The OES Capture disk log works and is continuous.** `RUN_1.csv` holds one unbroken 54.5-minute segment at a steady 0.8 s per row, and the file appends across days. [measured]
- **PLASMICON receives OES channels by position.** In Run B and Lab 3 the channels had custom names and PLASMICON still received the first four at full rate. [measured] The recipe engine can only use channels named `CH1` to `CH10`. [manual p. 42] Renaming caused a graphing crash. [user-reported, also in SOP Rev 5 "Navigating Graphing Screen"] Keep the names exactly `CH1`..`CH10`.
- **Channel settings last quarter:** Window 3 pixels, Mode Average. [measured: logged values come in thirds; archive notes agree]
- **Where the main lines sit on this spectrometer** (peak positions as this instrument reports them): Ar 750.3, Ar 811.2 to 811.5, Ar 763.2, Ar 419.7 to 420.0, Ar 426.6. [measured, `Mid Backside Run.csv` and Lab 3 spectra] Section 7 has the full table.
- **The Lab 3 recipe (CF4/H2/Ar, 200 W, 30 mTorr, bias off) removed about 150 nm in 20 minutes.** 312 nm before; 147 nm centre and 171 nm side after. That is 8.25 / 7.05 / 7.65 nm/min, with the centre faster than the edge. [user-reported thickness, measured time] No clear occurred.
- **The pressure PID raises the selected gas flows and leaves the others fixed.** In Lab 3, CF4/H2 went from 25/9 to about 35/13 sccm while Ar stayed at 4. [user-reported observation, consistent with manual p. 39] Every ratio to an argon line shifts when this happens.
- **Chiller trouble is real.** Four WATER TEMP alarms on Sept 17 (12:46, 13:07, 13:29, 14:39), each one disabling the RF sources. [measured, in the photo]
- **The plasma can drop out mid-run.** Run A went dark for about 4 minutes. [measured]

## 3. What last quarter did not establish

- **Any endpoint signature.** No channel or ratio has been seen to change at a verified oxide clear.
- **The etch rate of the baseline recipe.** No baseline run has thickness data in the archive.
- **Whether the turbo changed the etch rate.** See section 4.
- **Line identities.** "SiF 439.6", "CO 297.5", "CH 431" and "F-2 420" are labels given by position. None was confirmed by comparing an oxide wafer with a bare silicon wafer.
- **Gas hardware.** The archive disagrees with itself on whether the CF4 cylinder is pure or a CF4/Ar premix, on which MFC carries argon (MFC01 at 5 sccm or MFC03 at 4 sccm), and on the argon flow in Lab 3 (4.0 or about 5.6 sccm). The Gas Config screen was never photographed.
- **Why anything jumped.** Without process data, the Run A outage, the Lab 3 step and the flow inflation cannot be explained.

## 4. How far to trust the etch-rate numbers

| Number | Where it comes from | Trust | Why |
|---|---|---|---|
| 7 nm/min ("last quarter") | Only candidate on disk is Lab 3: 7.65 mean (8.25 centre, 7.05 side) | Arithmetic fine; inputs weak | Two unrecorded Filmetrics points. Different chemistry, power, pressure and bias state from the baseline, and nitrogen in the plasma. Not comparable to the other numbers. |
| 12.7 / 12.8 nm/min | SOP Rev 4 Appendix A (2024), baseline recipe | Low | No method, sample count or raw data. The same line says "as low as 4 nm/min". The recipe name says 12.7 and the appendix says 12.8. |
| 20.9 nm/min (blank oxide) | SOP Rev 4 Appendix A | Low | Same reasons |
| 7.11 (patterned, expired SPR 3622) and 7.37 (resist) | SOP Rev 4 Appendix A | Low | Anecdotal |
| ~15 nm/min (new turbo) | You | Unknown | Not in the archive. Need recipe as run, time, thickness before and after, and displayed flows. |

**The key point:** the historical baseline numbers already span 4 to 20.9 nm/min. About 15 nm/min sits inside that spread. "The new turbo made the etch faster" is not established. A pump cannot change gas residence time when pressure and flow are held fixed; it can only act through how dry the chamber gets during pump-down and through where GV1 ends up. [inferred from basic vacuum physics]

Things that could move the rate between runs, and that were never recorded:

1. GV1 position and how far the PID inflated the CF4 flow.
2. Which MFC carries argon, and whether the CF4 cylinder is pure or premix.
3. Air, nitrogen and water left in the chamber (base pressure, pump-down time).
4. Chamber wall history, including earlier H2 runs (seasoning).
5. Bias actually delivered: enabled or not, pulse frequency and duty, DC bias, reflected power.
6. ICP delivered power and match state, and how bright the plasma actually is (section 7.3).
7. Loading: blanket or patterned, whole wafer or piece.
8. Wafer temperature (the chiller faulted).
9. Stage height.
10. Metrology: where on the wafer, fit quality, how many points.
11. How etch time was defined (the first minute is not steady).

## 5. Beliefs to retire

| Belief carried forward | What the evidence says | Source |
|---|---|---|
| "The OES CSV is rolling and keeps only 30 minutes" (SOP Rev 5, OES section; project `CLAUDE.md` line 20 until it was corrected on 2026-12-01) | The on-screen **Trend View** keeps 3,600 points. That is 12 minutes at 0.2 s per point, 30 minutes at 0.5 s, 60 minutes at 1 s. The **disk log** from Channel Log Setup > Enable Logging is continuous (54.5 unbroken minutes in `RUN_1.csv`) and appends across sessions. Staff could not confirm this either way; the session 1 pump-down test does. | [manual p. 20] + [measured: `RUN_1.csv`] |
| Full-spectrum capture: "continuous unconfirmed" (old project `CLAUDE.md` line 20), left as something to ask staff | Staff were asked and do not know. The manual lists only one-at-a-time snapshots and scope exports. Test A (`LOGGING_QUESTIONS_RESOLVED.md`) checks the installed version's menus; the working method either way is timed snapshots or clipboard exports. | [manual] |
| "The archive has PLASMICON logs" | The two files are right-click exports of the PLASMICON OES graph: OES CH1 to CH4 only, exactly 60 minutes each. The real data logger writes to `C:\Users\Public\Documents\FLRIE300-C\Data\` and was never copied off the tool. | [measured] + [manual p. 43] |
| "Custom channel names crash the socket receiver" (`ARCHIVE/analysis/NEXT_RUN_SOURCE_OF_TRUTH.md`, marked VERIFIED) | Contradicted. Custom names streamed fine in Run B and Lab 3. The crash you saw was in graphing after a rename. Keep CH1..CH10 anyway. | [measured] + [user-reported] |
| "Turn the PID off to remove the flow confound" | The PID is the tool's only automatic pressure control. Last quarter retracted this too. Leave it on and record the flows. | [manual pp. 39, 56] |
| "The spectrometer is Ocean Optics" (SOP equipment list) | Almost certainly ASEQ Instruments (the software manual names ASEQ; snapshot files have 3,648 pixels, matching the ASEQ LR1). Read the Device field in the OES Capture status bar to confirm; that reading, not a question to staff, settles it. | See `LOGGING_QUESTIONS_RESOLVED.md`, Test A step 1 |
| "PRES1 is a Penning ion gauge" (SOP, software definitions) | The manual lists PRES1 as an Inficon PSG554 Pirani gauge. Check on the tool. | [manual, gauge table] |
| The literature table in `ARCHIVE/BIAS_H2_RECIPE_DEVELOPMENT_NOTES.md` | It describes Mackenzie 2013 as a Plasmionique oxide etcher with etch rates. The real paper is about film-thickness monitoring on a Plasma-Therm deposition tool. Treat every row of that table as unverified. | [measured: the PDF is in `ARCHIVE/Manuals&Literature/`] |
| Manual quotes "oldest data points are discarded", `Log Process Data = TRUE`, `D:\PLASMICON\LOGS` | Not in the manual text. | [manual] |
| Second recipe table in `ARCHIVE/Lab 3/analysis_generated/LAB3_ANALYSIS_REPORT.md` section C.1 (100 W, invented step names) | Fiction. The first table matches the photo. | [measured] |
| "The middle Lab 3 spectrum was taken during the plateau" | The file is stamped 16:04:48.4, after the step had ended. | [measured] |
| Bias-off ion energy "10 to 25 eV", the ±8/±10 nm uncertainty budget, the 7.38σ and 1.30σ figures, "viewport fogging caused the F decay" | Invented precision or unsupported cause. | [archive-claim] |
| "Run B's 810.9 nm trace is just noise" | It shows a sustained 12% drop over minutes 16 to 19 (minute means 490 to 497, then 474, 461, 454, 433, then 426 to 446). Weak, single-line, no thickness, but not noise. | [measured] |

## 6. What ruined progress, and the rule that answers each

| What went wrong | Rule for this quarter |
|---|---|
| No run reached a verified clear | Every oxide run gets a 5-point Filmetrics map before and after. Run times are set from the measured thickness. |
| The recipe changed mid-project (baseline to CF4/H2/Ar at 200 W, 30 mTorr, bias off) | One recipe, frozen, until an endpoint signature is reproduced on it. Tomorrow that is the approved baseline recipe. |
| Lab 3 ran in a nitrogen-rich plasma and nobody noticed | One OES channel watches nitrogen (337 nm) on every run. No H2 until the professor has looked at this. |
| No process data saved | Copy the PLASMICON data log after every run. Find out what it records yourself (Test B in `LOGGING_QUESTIONS_RESOLVED.md`); staff do not know. Until it holds pressure, flows, RF and DC bias, export the PLASMICON Pressure, RF Power, Gas Flow and OES graphs after each run and photograph the Gas, ICP and Bias screens every 5 minutes. |
| GV1 is throttled by hand, then the PID inflates flows by a different amount each run | Write down the CF4 flow reading during every etch. Only compare runs where it matches within about 2 sccm. |
| Exports of rolling buffers lost the first 7.7 minutes of eight Lab 3 channels | The disk log is the OES record; it is continuous, not rolling. Graph exports are a backup, taken within the buffer length (Trend View: 3,600 points). |
| The saturation threshold was edited during a run (16,300, then 20,000, 30,000, 60,000), clamping a channel | Set exposure and threshold before plasma. Change nothing after the first two minutes. |
| Signals too weak at 100 ms for the baseline recipe | Longer exposure (section 7.2). |
| Chiller faults, plasma dropout | Check chiller flow and temperature before pump-down. If the plasma drops out, note the time and treat the run as a rate run only. |
| Analysis overhead: many documents, no new data | One page of notes per session. New data before new documents. |
| Slow pump-down, turbo failure [user-reported] | Time each pump-down stage tomorrow. Follow the SOP pump and valve rules exactly, and raise the SOP contradictions in section 8 before relying on them. |

## 7. New observations from re-reading the raw files

These came from this quarter's re-analysis of the archived spectra. Positions, counts and times are [measured] unless tagged otherwise. The names given to lines ("Ar 750.4", "F 703.7", "N2", "CN" and so on) are assignments by position from standard line lists recalled from memory; they are [inferred], not confirmed on this tool.

### 7.1 Nitrogen in the Lab 3 plasma

The spectrum taken 3 minutes after ignition (`ARCHIVE/Lab 3/analysis_generated/extracted/Wafer 2/Wafer2_after_start.csv`) is dominated by molecular nitrogen bands: 315.5, 336.9 (51,144 counts), 353.9, 357.5 (49,659), 380.4 nm, with 385.6 to 390.0 nm pegged at the 60,000-count ceiling. Argon 750 was about 10,290. By the end of the run (`Wafer2_end.csv`) 336.9 nm had fallen to 8,334.

The Sept 14 baseline spectrum shows the same bands only weakly (about 100 to 165 counts against Ar 750 at 766).

- The source is not known: an air leak, air or water left from venting, air in the newly used H2 line, or a leaking N2 valve all fit. [inferred]
- The falling F and H traces and the 7.65 nm/min rate in that run were measured while the gas mixture was changing.
- The channels labelled "CO 297.7" and "F-2 420" sit where nitrogen and CN bands also emit, so they were not clean in that run.
- The 387 nm CN band saturated on a wafer with no resist. It cannot be used as a resist marker without a control run.

### 7.2 The baseline plasma is dim, and the lines are broad

From `ARCHIVE/Wafer_1_data/Mid Backside Run.csv` (Sept 14, 100 ms, 1 scan):

| Likely line (assigned by position) | Peak position on this instrument | Counts at 100 ms | Comment |
|---|---|---|---|
| Ar 750.4 | 750.3 | 766 | Strongest line; blended with Ar 751.5 |
| Ar 419.8 / 420.1 | 419.7 to 420.0 | 754 | Strongest blue line |
| Ar 811.5 | 811.2 | 585 | Not a good reference (see literature review) |
| Ar 426.6 | 426.6 | 508 | |
| Ar 763.5 | 763.2 | 467 | |
| Ar 430.0 | 430.0 | 233 | Sits on a crowded shoulder |
| Ar 706.7 | about 706.6 to 707.5 | about 115 | Barely above noise |
| "CO" 297.7 | 297.5 | 112 | Barely above noise |
| F 685.6 | 685.6 to 686.7 | about 65 to 85 | At noise level |
| F 703.7 | about 703.4 | about 40 to 50 | At noise level; sits on the wing of Ar 706.7 |
| "SiF" 439.6 | 439.6 | 75 | At noise level |
| N2 337 / 357 | broad | about 100 / 150 | No sharp peak |

- Single-pixel noise is about 29 counts (standard deviation, 200 to 240 nm, where there is no light).
- Nothing below 260 nm is above noise. The deep-UV CO lines from the patent literature are not usable here.
- Lines are about 2.5 nm wide at half height (for example Ar 763.5 spans 762.1 to 764.6 nm). Two lines closer than about 3 nm overlap. F 703.7 and Ar 706.7 are only partly separated.
- Caveat: the recipe for this Sept 14 run was never verified, so "baseline" here is the best available, not a certainty.

### 7.3 The plasma has run at very different brightness

- Ar 750 was 766 counts in the Sept 14 spectrum and about 10,290 in Lab 3, both at 100 ms. That is 13 times brighter. Lab 3 used twice the ICP power and three times the pressure, so some of that is expected.
- In Run A the 810.9 nm channel sat near 300 counts for 20 minutes, jumped past the 16,300 clamp, went dark for about 4 minutes, then came back near 470.
- In Lab 3 the Ar 750 channel stepped up 28% for 171 seconds (16:01:49 to 16:04:41) and did not fully return.

Hypothesis [inferred, general plasma behaviour, no source checked this session]: an inductive source at low power can sit in a dim, weakly coupled state or a bright, strongly coupled one, and can jump between them. If the baseline recipe at 100 W sits near that boundary, etch rate would vary a lot between runs with identical setpoints. This is unproven. The cheap test is to record "Ar 750 counts per 100 ms of exposure" for every run as a brightness number and see whether it tracks etch rate.

### 7.4 Possible thickness fringes

The fibre looks down at the wafer from the lid, and the manual says the OES signal can be used for reflectometry (p. 42). On an oxide wafer every line may carry a slow wave as the oxide thins. In Lab 3, Ar 430 went through a minimum near minute 11 and rose 6% while Ar 750 fell 15%. A simple reflectance model puts the 430 nm minimum at minute 11 to 12, which fits. But the model's timing for 750 and 811 nm does not fit, and Run B's 811 nm trace fell and stayed flat. So this is mixed evidence, and it needs a clean oxide run and a bare-silicon control. See `LITERATURE_REVIEW.md` section 3.2.

## 8. Problems in SOP Rev 5 to raise with the professor or technician

Do not change procedure on your own for items 1 to 5. They are questions for staff.

Items 6 and 7 are different. They are documentation errors about logging, staff have already said they do not know the answers, and you settle them yourself with the pump-down tests in `LOGGING_QUESTIONS_RESOLVED.md`. They are listed here only so the Rev 6 corrections are not forgotten.

1. **Shutdown order contradicts the safety rules.** Section 2.2 says "Never close AV2 if the turbo pump is on or spinning down." But "How to unload the wafer" says "Close all valves (AV1, AV2, GV1) fully" and then "Turn off the turbo pump". Ask which sequence is correct. Until told otherwise, follow the stricter Section 2.2 rule.
2. **Roughing threshold.** The SOP roughs to 5e-4 Torr on the mechanical pump before starting the turbo. The manual (p. 55) says the turbo can be started below 1 mTorr and (p. 54) warns against long mechanical pumping with no gas flow because of oil back-streaming. This may be a large part of the slow pump-down. Ask; do not change it.
3. **Post-etch argon purge.** "50 sccm under vacuum" does not say which valves are open. Appendix B says GV1 partly open with the turbo running. Last quarter's review flagged this. Ask for the exact valve states.
4. **Gauge names and ranges.** The SOP calls PRES1 a Penning ion gauge; the manual says Pirani. A reading of 3e-4 Torr is near the bottom of a Pirani's range, so it is a poor measure of how dry the chamber is.
5. **Gas line assignments disagree inside the SOP.** The equipment list has Ar on CH3/MFC03 and H2 on CH1/MFC01. Appendix A lists "1 (Ar): 5 sccm". The manifold step lists yet another order. Photograph Gas Config tomorrow.
6. **OES section (settle it yourself).** The 30-minute statements and "Ocean Optics" (section 5 above). Test A step 1 gives the spectrometer model; Test B Part 3 checks that the disk log is continuous (last quarter's `RUN_1.csv` says it is). Then correct the text: Trend View holds 3,600 points; the disk log is continuous and appends.
7. **Graphing section (settle it yourself).** "Log Record Toggle: sets whether graphed information is written to the log file" disagrees with the manual, which says logged channels come from the Data Log Config list. Test B Parts 1 and 2 show which is true: compare the data-log file's header with what is on the graphs.

## 9. Archive files worth re-using

| File | Use |
|---|---|
| `ARCHIVE/Lab 3/analysis_generated/FLRIE300C_Manual_utf8.txt` | Searchable tool manual |
| `ARCHIVE/Lab 3/analysis_generated/OES_Capture_Manual_utf8.txt` | Searchable OES Capture manual |
| `ARCHIVE/Wafer_1_data/Mid Backside Run.csv` | The only full spectrum near the baseline recipe |
| `ARCHIVE/Wafer_1_data/RUN_1.csv`, `RUN_2.csv` | Examples of the OES disk-log format; RUN_2 shows the logging slowdown |
| `ARCHIVE/Lab 3/analysis_generated/extracted/Wafer 2/` | Lab 3 spectra and exports; the nitrogen example |
| `ARCHIVE/Lab 3/analysis_generated/IMG_5454.png` | The only recipe photo |
| `ARCHIVE/analysis/reports/reference_oes_sop_extracted.txt` | Text of the USC OES SOP |
| `ARCHIVE/Manuals&Literature/` | Manuals, Mackenzie 2013, SOP Rev 4 |

## 10. Open questions

Questions only you can answer are in `QUESTIONS_FOR_STUDENT.md`. The ones that matter most for interpreting the archive: which recipe gave your 7 nm/min, the details of the ~15 nm/min runs, and whether the tool PC still has data-log files from Sept 14 and Sept 17.
