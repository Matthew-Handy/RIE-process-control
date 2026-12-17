# Session 1 (2026-12-02): timeline, process stability and data quality (agent A)

Scope: what the three raw files say about *when* things happened, *how steady* the process was, and *whether the data can be trusted* for endpoint work. The OES endpoint analysis itself is agent B's job and is not done here.

All times are the tool PC clock. Tags: **[logged]** = read directly from a logged column; **[inferred]** = deduced from a signature, because manual valves (AV1, AV2, GV1, gauge isolation) and the turbo are not logged; **[student]** = from your notes.

Raw files (read-only, unchanged; SHA-256 first 12 characters): `DATALOG_2026-12-02.csv` d1e64d2200ff, `OES_2026-12-02_S1_RUN1.csv` 9ae787e83098, `S1_OES-trend.txt` 511decff434f.

## 1. The short version

1. **The data set is good.** No gaps, duplicates or slow-downs in any file. The OES record covers **100 % of the plasma**, starting 151 s before bias-on and ending 137 s after RF-off. Your note "OES restarted ~11:34 with plasma already on" is wrong: the scan started at **11:26:44.5** and ran unbroken to 11:48:07.5.
2. **Plasma times.** Bias on 11:29:15.7, first light 11:29:17.0, ICP on 11:32:01.7, RF off 11:45:50.9. ICP-on time = **830 s (13 min 50 s)**, so step 15 was 13:50.00. Before that the wafer sat in a **bias-only plasma for 166 s**. Total plasma time 16 min 34 s.
3. **Pressure never reached the 10 mTorr setpoint.** The recipe moved past step 8 at 8.1 mTorr. Mean during the ICP period: 8.3 mTorr (17 % low); highest reading 9.5 mTorr.
4. **The PID is far too slow for a 14-minute step.** It acts as a pure integrator: 0.23 sccm of CF4 per mTorr of error per minute. CF4 crept from 25.1 to 30.5 sccm (+21 %) and "Ar" from 5.54 to 6.67 sccm (+20 %), still rising when RF went off. The gas mixture and flow were therefore never constant during the etch.
5. **The pressure reading sagged between about +6.5 and +10 min after ICP on (11:38:30 to 11:42:00)**, from 8.9 to 7.1 mTorr, although flow was rising. Flow divided by pressure went from 45 to 59 L/s (+31 %) and then stayed there. It is not the electrical glitch described in section 5.2, and the two brightest argon channels show no sharp break in that window, so it may be the gas or it may be the gauge (section 5.3). Agent B should check the other OES channels there.
6. **GV1 history is not what the notes say.** At gas-on the chamber already sat at 6.6 mTorr with CF4 alone, so GV1 was already throttled. It was then opened fully (1.0 mTorr for 70 s) and closed again to 8.1 mTorr. All inferred from pressure at constant flow (Fig 5).
7. **Pump-down took 72.6 min from MECH1 start to gas-on**: 32 min roughing, 10.5 min more to the SOP's 3e-4 Torr, then you waited to 9.7e-5 Torr. Roughing stalled at about 0.9 mTorr; it never held 5e-4 Torr by itself.
8. **The recipe name says 10MIN but the etch step ran 13:50.** That equals the plan's rule (0.093 min per nm) applied to the 148.6 nm mean thickness (13 min 49 s).
9. **Not in the log at all:** DC bias, MFC setpoints, pressure setpoint, PID state, recipe step number, GV1/AV1/AV2 position, turbo state. The column called "Throttle Valve Reported Position" reads 40.0000 all day and is almost certainly the substrate height [inferred].

## 2. File audit

Table: `tables/A_file_audit.csv`, `tables/A_oes_crosscheck.csv`. Figure: `figures/A_fig6_data_quality.png`.

| File | Rows x columns | Span (PC clock) | Row spacing | Gaps / duplicates | NaN |
|---|---|---|---|---|---|
| DATALOG (PLASMICON, header says format V1.2) | 43,620 x 41 | 00:00:00.1 to 12:07:08.1 | 1.0 s (43,487 rows), 1.1 s (111), 0.9 s (21) | 0 / 0 | Only the 12 OES columns, for the first 37,876 rows (until the first scan at 10:31:23.9) |
| OES disk log CSV | 856 x 13 | 11:26:44.519 to 11:48:07.019 | 1.500 s (1.497 to 1.503) | 0 / 0 | none |
| OES Trend export | 2,567 x 24 (12 time/value pairs) | 11:26:44.5 to 11:48:07.5 | 0.5 s exactly | 0 / 0 | none |

Units as logged: OES in counts; PRES1, PRES2 in Torr; water in L/min and deg C; MFCs in sccm (as displayed, i.e. in each controller's calibration gas); RF in W; match positions in %.

**What the columns can and cannot show**

| Column | Limit found in the data | Consequence |
|---|---|---|
| PRES2 (process gauge) | Clamped at 9.999 Torr above and **5.0e-4 Torr** below. Manual rates this gauge (Instrutech CDM900) from 5e-3 to 10 Torr. | 10 mTorr is only 2x the bottom of its rated range. Its zero cannot be checked because the reading clamps. Treat absolute pressure as uncertain by several tenths of a mTorr. |
| PRES1 (vacuum gauge) | Real only from 10:51:25 to 11:18:30 (isolation valve open). Otherwise a placeholder near 5.95e-11. | `pres1_torr` in the aligned table is blank outside that window. |
| RF forward / reflected | Whole watts only. Values seen: 0 and 100 (ICP), 0 and 20 (bias). | "Reflected 0" means below 1 W. No ramp or ripple can be seen. |
| Match positions | Whole percent only. | Drift below 1 % is invisible. |
| OES columns | Hold the last value when the scan is stopped. | Stale values are removed in `aligned_1s.csv` (`oes_fresh` flag). Fresh spans: 10:31:23.9-10:31:43.9, 10:32:03.9-10:32:15.9, 11:26:44.6-11:48:07.9. |
| MFC readings | MFC04 pegged at exactly 50.000 sccm in the line purge (its full scale). MFC01 read 0 for 18 s after its valve opened, then jumped to 4.2 sccm. | A pegged reading is not a flow measurement. The 0-then-4.2 jump is consistent with a low-flow cut-off near 2 % of full scale [inferred], so "0" may not mean no flow. |

**Do the three OES records agree?** Yes, exactly.
- All 856 CSV rows match a trend sample in all 12 channels. The CSV is **every 3rd** trend sample, with no exception. CSV time minus trend time label = +0.019 s.
- All 1,284 fresh DATALOG rows match a trend sample. The DATALOG takes **every 2nd** trend sample. One phase slip at 11:36:17.7-11:36:18.7 (steps of 1 then 3 samples); nothing is lost in the trend export. DATALOG time minus trend time = +0.1 to +0.7 s.
- So the three clocks agree to better than 1 s, and **the trend export is the full-resolution record** (0.5 s). The CSV holds one third of the samples and the DATALOG half.
- "Log Interval 1000 ms" gave 1.5 s rows. Likely reason [inferred]: the logger writes at the first scan *after* 1.0 s has passed, and scans arrive every 0.5 s.
- No snapshot or dialog disturbance is visible anywhere in the main scan (compare last quarter's `RUN_2.csv` slowdown).

**Scan setup.** A new point arrives every 0.5 s, every value is an exact multiple of 1/7 count (100 % of cells), and neighbouring dark samples are uncorrelated (lag-1 autocorrelation -0.09 to +0.10). So each point is one scan cycle of at most 0.5 s, averaged over 7 pixels. This is **not** "500 ms x 10 scans" (that would give a point every 5 s). Most likely 500 ms x 1 scan; the exposure itself is not recorded in any file.

**Channel names.** The OES CSV header carries the wavelengths actually set, and they match your list: 750.6, 685.3, 336.9, 703.4, 656.5, 179.8, 297.7, 439.4, 179.8, 387.2, 706.9, 420.0 nm. Mapping in `tables/channel_map.csv`. The "H-beta" and "CO-related2" columns are identical in every row (both parked at 179.8 nm).

## 3. Timeline rebuilt from the data

Full list with evidence and uncertainty: `tables/events.csv` (47 events). Overview: `figures/A_fig1_day_overview.png` (starts at 09:25; from 00:00 to 09:25 the tool sat idle and every column is flat).

| PC clock | What | Basis | Your note | Verdict |
|---|---|---|---|---|
| 00:00:00 | DATALOG starts; chamber above 10 Torr, pump off, water flow 0 | logged | at atmosphere 09:28-09:31 | agrees |
| 09:35:58 | Chiller on: flow 0 to 2.5 L/min; water cools 22.6 to 18.9 C in about 20 min | logged | | |
| 10:10:24 | 6 s flow pulses on MFC01 (83 sccm) and MFC02 (46 sccm) with valves closed | inferred: cylinders / manifold opened | | |
| 10:12:43.7-48.7 | Vent valve VE05 open for 5 s | logged | door alarm 10:12:51 | agrees |
| **10:16:23.7** | **MECH1 start** | logged | | |
| 10:31:24-10:32:16 | Two short OES bursts (21 s and 13 s) | logged | scan + background ~10:30-10:32 | agrees |
| 10:44:10 | Roughing reaches 1 mTorr (31 s median), then stalls at 0.85-1.02 mTorr | logged | | |
| 10:47:55 | PRES2 rises 0.91 to 1.47 mTorr in 8 s | inferred: AV1 closed | | |
| **10:48:23** | PRES2 drops to its 0.5 mTorr floor in 4 s and stays there until gas-on | inferred: GV1 opened, turbo started | turbo ~10:51-10:52 | **disagrees by ~3 min**, unless 10:51 was the turbo reaching NORMAL |
| 10:51:22 | Gauge isolation opened: PRES2 burst to 7.5 mTorr (3 s); PRES1 overshoots to 26 mTorr, then decays | logged signature | 10:51:21 | agrees within ~1 s |
| 10:58:51 | PRES1 = 3e-4 Torr (SOP base criterion) | logged | | |
| 10:53:08, 10:59:50, 11:05:39, 11:10:51 | Four single-sample PRES1 bursts (+23 to +55 %), each gone in ~10 s | logged; cause unknown | | ask |
| **11:18:29.5** | Gauge isolation closed; last reading **9.7e-5 Torr**, still falling 3 %/min | logged signature | | |
| **11:26:44.5** | **OES scan and disk log start** | logged | restarted ~11:34, plasma already on | **disagrees: 151 s before bias-on, no restart** |
| 11:28:56.6 | Recipe starts: VE04 opens, VE01 1 s later | logged | | |
| 11:29:04 | CF4 at 25 sccm; pressure settles at 6.6 mTorr with CF4 alone | logged | | GV1 already throttled |
| **11:29:15.7** | **Bias on** (step 7); 20 W forward 1 s later; MFC01 reading appears in the same row | logged | bias before ICP | agrees |
| 11:29:17.0 | First light: 750.6 nm jumps from 4 to 1,016 then 2,969 counts | logged (trend) | plasma visible ~11:32 | glow starts 165 s earlier (dim) |
| 11:29:39-11:30:18 | Pressure falls 6.2 to 1.1 mTorr at constant flow | inferred: GV1 opened | closed GV1 at step 8 | opened first, then closed |
| 11:31:38-11:32:01 | Pressure rises 1.1 to 8.1 mTorr at constant flow | inferred: GV1 closed | 8.0E-3 at ~11:32 | agrees (8.12) |
| **11:32:01.7** | **ICP on** (steps 8 to 14 pass inside 1 s); PID starts | logged | plasma ~11:32 | agrees |
| 11:34:28.7, 11:34:59.7 | ICP match load 44 to 43 %, tune 37 to 38 % | logged | | |
| **11:45:50.9** | **RF off**, ICP and bias together; light out at 11:45:51.5 | logged | 11:46 PC | agrees |
| 11:46:15.9 | Gas valves close | logged | | |
| 11:48:07.5 | OES scan stopped | logged | | |
| 11:52:41-11:56:27 | Ar purge on MFC01: 50.5 sccm for 193 s at 8.6 mTorr | logged | ~11:48-11:52 | **disagrees by ~4 min** (the 3 min phone offset explains most of it, not all) |
| 11:57:01-12:00:38 | CF4-line purge: MFC04 pegged at 50.000; 14.4 mTorr, stepping to 34.0 mTorr at 11:59:18 | logged | then CF4-line purge | agrees |
| 12:07:08 | DATALOG copy ends. MECH1 still on, PRES2 at floor | logged | turbo STOP; copy 12:04-12:09 | turbo stop is **not in the file** |

**Durations**

| Quantity | Value | How |
|---|---|---|
| ICP-on time | **830.0 s +/- 0.5 s** from OES light (11:32:01.5 to 11:45:51.5); 829.2 s +/- 1 s from the enable flags | step 15 = 13:50.00 confirmed |
| Bias-only time before ICP | **166 s** | enable flags |
| Total plasma time | **994.5 s = 16 min 34.5 s** | first light to light out |
| Gas-on to RF-off | 16 min 54 s | |

**Recipe steps as timed from the log** (`tables/A_recipe_steps.csv`; step numbers from the recipe photo)

| Recipe steps | From - to | Duration |
|---|---|---|
| 0-6: valves open, flows set, wait for flows | 11:28:56.6 - 11:29:15.7 | 19 s |
| 7-8: bias on, "User closes GV1" wait | 11:29:15.7 - 11:32:01.7 | 166 s |
| 9-14: pressure setpoint, PID on, auto-tune, ICP setpoint, ICP on | inside one log row | under 1 s |
| 15: "Do process" | 11:32:01.5 - 11:45:51.5 (OES) | 830 s |
| 16-24: RF off, PID off, flows to 0, valves close | 11:45:50.9 - 11:46:15.9 | 25 s |

Recipe as run, checked against the log: bias 20 W and ICP 100 W forward [logged]; CF4 25.1 sccm at start [logged]; "Ar" **5.57 sccm, not 5** [logged]; substrate 40 mm [inferred column]; pulsing, DC bias and setpoints cannot be checked from these files.

## 4. Pump-down

Figure: `figures/A_fig2_pumpdown.png`. Table: `tables/A_pumpdown_milestones.csv`.

| Milestone | PC clock | Minutes after MECH1 start |
|---|---|---|
| 1 Torr | 10:16:57 | 0.6 |
| 10 mTorr | 10:19:39 | 3.3 |
| 5 mTorr (bottom of PRES2 rated range) | 10:25:45 | 9.4 |
| 2 mTorr | 10:36:05 | 19.7 |
| 1 mTorr (31 s median) | 10:44:10 | 27.8 |
| Stalls at 0.85-1.02 mTorr | 10:44-10:48 | 28-31.5 |
| Pinned at 0.5 mTorr floor (turbo step) | 10:48:23 | 32.0 |
| PRES1 3e-4 Torr | 10:58:51 | 42.5 |
| PRES1 2e-4 Torr | 11:03:15 | 46.9 |
| PRES1 1e-4 Torr | 11:17:30 | 61.1 |
| Gauge isolated at 9.7e-5 Torr | 11:18:30 | 62.1 |
| Gas on | 11:28:57 | 72.6 |

Findings:
- **Roughing alone did not reach the SOP's 5e-4 Torr.** One noisy sample touched the floor at 10:45:31; the one-minute medians stayed between 0.85 and 1.02 mTorr for the last 4 minutes. The floor was reached only when GV1 opened to the turbo.
- **The SOP's 5e-4 Torr criterion is the display floor of PRES2**, a factor of 10 below the gauge's rated range. At that level the reading is noise (0.16 mTorr sd) on an unknown zero. It is not a measurement. The manual's own rule is "turbo can be started below 1 mTorr", which the tool reached at 27.8 min.
- Turbo phase: 10.5 min from the turbo step to 3e-4 Torr; base pressure still falling when the gauge was isolated.
- Caveat: when the gauge isolation valve opened, PRES2 jumped to 7.5 mTorr for 3 samples (10:51:22-24) and PRES1 started at 26 mTorr. So real gas was trapped behind that valve and was let into the pumped chamber. The first few minutes of the PRES1 curve are that pocket and the gauge settling, not the chamber.
- **Comparison with SOP and archive.** SOP: rough to 5e-4, base 3e-4 or less. Manual: start turbo below 1 mTorr, process in the 1e-5 Torr range. Today's base (9.7e-5) meets the SOP and nearly meets the manual. The archive holds **no measured pump-down time or base pressure at all**: no DATALOG was ever copied off the tool. The "3 to 5 minutes typical roughing" in the archived SOP draft is an AI-drafted claim and is contradicted by today (28 to 32 min). Last quarter's "long pump-down" exists only as your recollection. **Older DATALOG files, if any survive, are only on the lab PC** (`C:\Users\Public\Documents\FLRIE300-C\Data\`).
- The plan assumed 45 min; the real figure to plan with is about 45 min to the SOP base and 60+ min to 1e-4 Torr.

## 5. Process stability during the etch

Figures: `figures/A_fig3_plasma_stack.png` (overview), `figures/A_fig4_pid_pressure.png` (PID detail), `figures/A_fig5_gv1_handoff.png` (start-up). Numbers: `tables/process_summary.csv`, `tables/A_window_stats.csv`.

### 5.1 Start-up and hand-off (11:28:57 to 11:32:02)

- With CF4 alone at 25.1 sccm, PRES2 settled at **6.6 mTorr**. A fully open GV1 gives about 1 mTorr at this flow (see below), so **GV1 was already mostly closed when the recipe started** [inferred].
- From 11:29:39 pressure fell to **1.0 mTorr** (mean 1.03, 11:30:28-11:31:28) with flows unchanged (25.10 / 5.57 sccm). Flow / pressure = 377 L/s, a plausible wide-open turbo. [inferred: GV1 opened fully]
- From 11:31:38 pressure rose again and the recipe moved on at **8.12 mTorr**, 19 % below the 10 mTorr that step 8 waits for. Either the "==" test has a wide tolerance, or the 1 s log missed a brief touch of 10 mTorr, or the step was skipped by hand.
- The same second, steps 9 to 14 ran: pressure setpoint, PID on, auto-tune, ICP on. Pressure then kept rising to 9.0 mTorr by 11:32:12 (GV1 still moving or ignition; cannot separate).
- **The wafer saw 166 s of 20 W bias-only plasma** at 6 mTorr, then 1 mTorr, then rising pressure. The glow never went out (750.6 nm minimum 245 counts against a dark level of 4 +/- 14). Whether this etches oxide is unknown; DC bias is not logged.
- Bias ignition: one sample of 1 W reflected at 11:29:22.7 (the only non-zero reflected reading of the day). Bias match moved from its rest position 32/34 % (load/tune) to 36/36 %. **Pressure transient:** 6.79 mTorr before, 5.77 mTorr 8 s later (-15 %). The MFC01 flow reading appears in the same second and GV1 may already have been moving, so the cause is ambiguous.
- ICP ignition: light went 292 to 7,445 to 16,282 counts in three 0.5 s samples. The 420.0 nm channel spiked to 39,069 counts and relaxed over about 90 s. The bias match jumped to 33/33 % and never moved again. **Pressure transient:** 8.12 mTorr in the last row before, 7.47 mTorr 1 s after, 9.02 mTorr 11 s after. The dip falls inside the first read-out offset episode (section 5.2) and GV1 was still being closed, so it cannot be called a gas transient.

### 5.2 Pressure versus the 10 mTorr setpoint

| Window (after ICP on) | Mean PRES2 (mTorr) | sd | min / max |
|---|---|---|---|
| Whole ICP period | **8.30** | 0.62 | 6.71 / 9.50 |
| First 60 s | 8.67 | 0.48 | 7.47 / 9.12 |
| Minutes 1-6 | 8.78 | 0.39 | 7.71 / 9.50 |
| Minutes 6-10 | 8.14 | 0.55 | 6.71 / 9.39 |
| Minute 10 to end | 7.72 | 0.32 | 6.84 / 8.43 |

- Mean error **-1.7 mTorr (-17 %)**. Within +/-10 % of setpoint for 16 % of the time; within +/-5 % for 0.1 %. The setpoint was never reached.
- 31 s median: plateau 8.9-9.1 mTorr until about +6.5 min, minimum **7.13 mTorr at 11:41:58** (+9.9 min), back to 8.08 mTorr at RF off.
- No oscillation: the loop is too slow to oscillate. Short-term noise is 0.20 mTorr sd (2.4 % of reading).
- **The square dips are not real pressure.** 17 episodes, 143 s in total (17 % of the ICP period), each a step of **-0.59 mTorr** lasting 4 to 31 s. The isolated PRES1 channel, which no gas can reach, shows the same steps at the same seconds (correlation 0.79 after removing slow trends; Fig 4, top two panels). The OES does not react (correlation 0.13 for 750.6 nm). So they are a common electrical offset on both gauge inputs, cause unknown. They also occur during bias-only (22 s). The PID does see them, but they add only about 6 % to its integrated error.
- Related warning: the isolated PRES1 channel also shifts by a fixed amount whenever a gas valve is open (5.9515 idle, 5.9470 with VE01+VE04, 5.9491 VE01 only, 5.9478 VE04 only, in units of 1e-11). If PRES2 carries a similar shift, it reads low by a few tenths of a mTorr whenever gas flows. Today's data cannot test this because PRES2 was at its floor before gas-on.
- After the gas valves closed, PRES2 read above its floor in about 70 % of samples for 3 minutes (mean 0.62 mTorr), against 0 % in the 30 minutes before gas-on. So the gauge zero moved by a few tenths of a mTorr across the run, or something desorbed.

### 5.3 The unexplained change at +6.5 to +10 min

Flow divided by pressure is what the throttled pump appears to remove. With GV1 untouched and the gas unchanged it should be constant.

| Window | Flow / pressure (L/s) |
|---|---|
| CF4 only, before bias (GV1 as found) | 48 |
| ICP minutes 1-6 | 44.7 |
| ICP minutes 10.5-13.5 | 58.7 |
| Ar purge at 50.5 sccm, PID off (11:53-11:56) | 74 |

- It sat at 45 L/s for 6.5 minutes, climbed through 48 L/s at 11:38:58 (+7.0 min), 52 at 11:40:15 (+8.2), 56 at 11:41:20 (+9.3), and then held 58-60 L/s to the end. A **+31 % step-like change** (Fig 4, bottom panel).
- Had it stayed at 45 L/s, the PID's extra flow would have brought the pressure to 10.5 mTorr by RF off. Instead the reading ended at 8.1.
- The Ar purge value (74 L/s) divided by the square-root mass ratio of CF4 to Ar (1.48) is 50 L/s, which matches the cold CF4 value at gas-on (48). So GV1 seems to have ended at about the position it started in [inferred, assumes GV1 was not moved between RF off and the purge].
- Against that cold-gas reference, the plasma-on pressure was **14 % higher than expected early** (9.00 against 7.90 mTorr, minutes 1-6) and **13 % lower than expected late** (7.76 against 8.95 mTorr, minutes 10.5-13.5).
- It is not the electrical offset of section 5.2: the isolated PRES1 channel stays on its baseline (5.943 to 5.948) between episodes all through +5.5 to +10.5 min.
- The two brightest argon channels do not show a sharp break there. Slope in the windows +3.5-6.5 / +6.5-10 / +10-13.5 min: 750.6 nm +1.7 / +2.1 / +1.6 % per min; 420.0 nm -0.2 / +0.4 / +0.2 % per min. A real 20 % pressure drop would normally be expected to show in argon emission, so this leans slightly towards a gauge effect; the other channels are agent B's to judge.

Candidate causes, none proven:
1. A real change in the gas (less dissociation, or more gas consumed at surfaces) once the surface being etched changed. The oxide itself is far too little to change the gas load directly (about 0.07 sccm averaged over the etch, estimated for a 100 mm wafer), so it would have to act through the plasma chemistry.
2. Gauge zero drift as the gauge warms. The gauge is at the bottom of its range and its zero did move across the run (section 5.2), though the after-run shift was upward, which is the wrong direction.
3. GV1 or wall-condition change (seasoning). GV1 is not logged.

This needs a repeat run before it means anything. It is listed here because it is the largest non-OES signal in the run and it falls where an endpoint could plausibly be.

### 5.4 Flows and PID action

- Before the PID (bias-only): MFC04 25.10 sccm (setpoint 25, +0.4 %); MFC01 **5.57 sccm (setpoint 5, +11 %)**. MFC01 is a 200 sccm controller working at 2.8 % of full scale, so an error of this size is not surprising [general MFC behaviour, not checked against this unit's data sheet].
- During the ICP period: MFC04 25.11 to **30.50 sccm (+21.5 %)**; MFC01 5.54 to **6.67 sccm (+20.4 %)**. Time averages 27.27 and 6.01 sccm. The reading ratio CF4/"Ar" stayed at 4.53 to 4.57: the PID scales both gases together.
- Flow by minute (CF4 / "Ar", sccm): +1 min 25.38 / 5.60; +3 25.93 / 5.73; +5 26.29 / 5.80; +7 26.81 / 5.92; +9 27.69 / 6.11; +11 28.98 / 6.34; +13 30.10 / 6.59.
- **The controller behaves as an integrator.** CF4 flow = 24.95 + 0.230 x (integral of error in mTorr-min), R2 = 0.996, residual 0.10 sccm. A plain straight line in time fits worse (R2 = 0.949). Adding a proportional term changes nothing (Kp = 0.002 sccm/mTorr). For "Ar" the slope is 0.047, i.e. 1/4.9 of the CF4 slope.
- Independent check in 13 one-minute blocks: CF4 flow change per minute = 0.315 x (mean error - 0.49 mTorr), r = 0.99. So the rate is 0.23 to 0.32 sccm/min per mTorr, and the fit hints at a dead zone of about 0.5 mTorr (the configured deadband is not known).
- At a 1 mTorr error it takes **4.3 minutes to add 1 sccm of CF4**. Closing the 1.9 mTorr gap at hand-off needed about +6.6 sccm in total (at 45 L/s), so the loop could not settle inside a 14-minute step.
- Consequence for the OES: every line intensity and every ratio to an Ar line rides on a 20 % flow ramp plus a 2 mTorr pressure excursion. These are slow, smooth confounds, not steps.

### 5.5 RF and matching

- ICP forward 100 W, bias forward 20 W for every sample; ICP reflected 0 W throughout (below 1 W). No dropout: 750.6 nm minimum during ICP was 15,973 counts.
- ICP match (MATCH1), load/tune: rest 44/37 %; load to 43 % at 11:34:28.7 (+147 s); tune to 38 % at 11:34:59.7 (+178 s); then unchanged for the remaining 10.9 minutes and left at 43/38 %.
- Bias match (MATCH2), load/tune: rest 32/34 %; 36/36 % during bias-only; 33/33 % from 1 s after ICP ignition to the end.
- As a seasoning proxy this is weak with 1 % resolution: one step on each ICP capacitor in the first 3 minutes, nothing after. Keep the end positions (43/38, 33/33) as the reference for the next run.

### 5.6 Cooling water

- Flow 2.506 +/- 0.030 L/min during the ICP period, minimum 2.42 (limit 2.0).
- Temperature 18.89 C at bias-on, 19.13 C at RF off (**+0.24 C**), peak 19.21 C at 11:51:36. The reading moves in steps of 0.03-0.12 C (chiller cycling or sensor resolution).
- No correlation with the pressure dips (r = -0.01).

## 6. Data-quality verdict for endpoint analysis

Table: `tables/A_oes_data_quality.csv`. Figure: `figures/A_fig6_data_quality.png`.

| Question | Answer |
|---|---|
| Coverage of the ICP etch | **100 %** (1,656 trend samples, no gaps) |
| Coverage of the bias-only plasma | **100 %** (327 samples) |
| Dark baseline before plasma | 130 s before gas-on (11:26:45-11:28:55) |
| After-glow / dark after RF off | 137 s |
| Saturation | None seen. Highest value 39,069 counts (420.0 nm, ignition spike) = 60 % of 65,535. Steady-state maximum 25,150 (750.6 nm) = 38 %. Values are 7-pixel averages, so a single saturated pixel cannot be ruled out, but nothing flat-tops. |
| Noise | Dark sd 13-14 counts per 0.5 s sample on every channel. Short-term sd from 60 s after ignition (10 s median removed): 0.28 % (420.0), 0.30 % (750.6), 0.34 % (336.9), 0.48 % (387.2), 0.62 % (439.4), 0.80 % (706.9), 1.1-1.3 % (656.5, 703.4, 685.3, 297.7). |
| Dark offsets | Not zero after "background subtraction": +3 to +54 counts depending on channel (largest: 439.4 nm +54, 656.5 nm +42, 420.0 nm +37). Subtract the per-channel dark mean before forming ratios of weak lines. |
| Weakest useful lines | F 703.4 and 685.3 nm and CO 297.7 nm sit near 2,000-2,200 counts, about 150x the dark noise. Far better than last quarter's noise-level F lines. |

**Usable:** the whole OES record; all process columns at 1 s; exact on/off times.

**Use with care:**
- Use the **trend export** (0.5 s) or the DATALOG columns (1 s). The disk CSV has only every third sample.
- First 60 to 90 s after ICP on: GV1 still settling, ignition spike, bias match jump. Exclude from any baseline.
- +147 s and +178 s: ICP match steps.
- +6.5 to +10 min: the pressure / pumping change of section 5.3. Any OES change here must be shown not to be just pressure.
- Whole run: 20 % flow ramp on both gases.
- The bias-only 166 s counts as etch exposure of unknown strength.

**Gaps that matter:** no DC bias; no setpoints or PID state; no GV1 position; no full spectra in these three files; turbo stop not captured. **Gaps that do not matter:** the OES was not running between 10:32:16 and 11:26:44 (no plasma then).

For the etch-rate arithmetic (not otherwise treated here): if the oxide cleared, the mean rate from 148.6 nm is at least 10.7 nm/min over the 13.83 min of ICP, or at least 9.0 nm/min over the full 16.58 min of plasma.

## 7. Tables for the other agents

| File | Content |
|---|---|
| `tables/aligned_1s.csv` | 9,727 native DATALOG rows from 09:25:00 to 12:07:08 (no interpolation). Columns: `time_pc`, `t_since_icp_on_s` (zero = 11:32:01.7), `t_since_bias_on_s` (zero = 11:29:15.7), `phase`, pressures with validity and clamp flags, flows, valves, RF, match, water, `oes_fresh`, `oes_trend_time`, and 12 OES columns named by real wavelength (`oes_750p6` ...). Stale OES values are blank. Rows before 09:25 are omitted: nothing changes in them except water temperature (22.0-22.5 C) and a few one-sample MFC reading glitches (1.4 sccm or less). |
| `tables/A_oes_trend_0p5s.csv` | The trend export with the same two time-zero columns and real-wavelength names (2,567 rows). |
| `tables/channel_map.csv` | Stale label, wavelength set, column names in each file, what the channel is pointed at (unconfirmed), used or not. |
| `tables/events.csv` | 47 events with evidence, basis (logged / inferred), uncertainty, your statement and whether it agrees. |
| `tables/process_summary.csv` | The numbers quoted in this report (some rounded here). |
| `tables/A_window_stats.csv`, `A_recipe_steps.csv`, `A_pumpdown_milestones.csv`, `A_oes_data_quality.csv`, `A_oes_crosscheck.csv`, `A_file_audit.csv`, `A_key_numbers.json` | Supporting tables. |

Note on time zero: agent B's tables (`tables_B/timeline_B.csv`) use the OES ignition sample, 11:32:01.5, as t = 0 and 11:29:16.7 (bias forward power) as bias-on. This report uses the enable-flag rows, 11:32:01.7 and 11:29:15.7. The two conventions differ by 0.2 s and 1.0 s; the event times themselves agree.

Reproduce (Python 3.14, pandas 2.3.3, numpy 2.4.4, matplotlib 3.10.9):

```
python -P scripts/A_01_build_tables.py "<raw folder>" "<this folder>"
python -P scripts/A_02_figures.py "<this folder>"
```

`-P` is used instead of `-I` because `-I` hides the user-site pandas on this laptop. The scripts live apart from the raw data and take paths as arguments. The DATALOG's user header line is skipped and never written out.

## 8. Caveats

- Everything about GV1, AV1 and the turbo is inferred from pressure. The data cannot tell a valve move from any other change in pumping.
- PRES2 is used at 0.1 % of its full scale. Absolute values near 10 mTorr could be off by several tenths of a mTorr; the electrical offsets in section 5.2 show the read-out is not clean at that level.
- Flow readings are what the software displays. Whether MFC01 really carries argon, and what correction factors apply, is not in these files.
- "Flow / pressure" mixes gases of different mass and ignores plasma heating. It is a consistency check, not a pumping-speed measurement.
- One run. Nothing here separates a repeatable effect from a one-off.

## QUESTIONS FOR STUDENT

1. **GV1.** Was GV1 already partly closed when you pressed Run? The data show 6.6 mTorr with CF4 alone at 11:29:05, then a drop to 1.0 mTorr (11:29:39-11:30:18), then a rise to 8.1 mTorr (11:31:38-11:32:01). Did you open it and close it again? Did you touch it at any time after 11:32:12, in particular between 11:38 and 11:42, or between RF off and the Ar purge?
2. **Step 8.** Did the recipe move past "User closes GV1" by itself at about 8.1 mTorr, or did you press something (skip / next / resume)?
3. **Turbo start.** What time did you press the turbo start button, and when did it show NORMAL? The pressure signature says GV1 opened / turbo started at 10:48:23 PC; your note says 10:51-10:52.
4. **OES restart.** Your note says the scan was restarted at ~11:34 with plasma on. The files show one unbroken scan from 11:26:44.5. Did anything happen in OES Capture around 11:34 (a dialog, a view change, a snapshot)? Were any snapshots or clipboard exports taken during the run, and at what times?
5. **Scan setup.** What were Exposure Time and Number of Scans during the run? The data show a new point every 0.5 s, which does not fit 500 ms x 10 scans. Was the background taken with 10 scans and the run with 1?
6. **Purge times.** Were "Ar purge 11:48-11:52" and similar notes read off the phone? The log puts the Ar purge at 11:52:58-11:56:10 and the line purge at 11:57:15-12:00:03 PC.
7. **Line purge step.** At 11:59:18 the pressure jumped from 14.4 to 34.0 mTorr with MFC04 pegged at 50. Did you close GV1 further, or change something at the manifold or regulator?
8. **Turbo stop.** When did you press STOP and when had it stopped? The DATALOG copy ends at 12:07:08 with the turbo still pumping. A second copy of `DATALOG_2026-12-02.csv` from the tool PC, taken next session, would contain the spin-down and vent.
9. **PRES1 bursts** at 10:53:08, 10:59:50, 11:05:39 and 11:10:51 PC: were you doing something at the tool each time (RF cable, lid lock, a valve, a screen)?
10. **Pressure Control Config.** Did you photograph it (gain, integral time, derivative time, deadband, MFC selection)? Those numbers are needed to explain the 0.23 sccm per mTorr-min ramp.
11. **Screen readings during the run.** Do your photos show DC bias, the MFC setpoints and the process pressure? In particular any photo between 11:38 and 11:42 PC.
12. **MFC01 gas.** Did you read the manifold: is channel 1 really on argon? Did the Gas screen setpoint for MFC01 read 5.00 while the flow read about 5.6?
13. **Flow pulses at 10:10:24** (MFC01 83 sccm, MFC02 46 sccm for 6 s, valves closed): was that you opening the cylinders or setting the manifold?
14. **Older logs.** Are DATALOG files from last quarter (Sept 10, 14, 17 and the later ~15 nm/min runs) still in `C:\Users\Public\Documents\FLRIE300-C\Data\` on the tool PC? They would give the first real pump-down and flow history.
15. **Post-etch Filmetrics.** Not part of this analysis, but the three "0.0 nm" spots need positions and a fresh baseline before the clear is called verified.
