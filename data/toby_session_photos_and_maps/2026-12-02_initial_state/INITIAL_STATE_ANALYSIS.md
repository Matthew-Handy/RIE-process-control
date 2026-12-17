# Initial tool state, 2026-12-02 09:28-09:31 (before any action)

Source: 11 phone photos in this folder (01_icp ... 11_oescapture_table). All 11 were read directly for this note. A login sticker is legible in photo 01 (and partly in 08); its contents are deliberately not transcribed anywhere. Crop those two photos before sharing this folder.

## Observed state

| Item | Observed | Photo |
|---|---|---|
| Login | `admin` session already active in PLASMICON | all |
| Pressures | Vacuum 6.0E-11 Torr (gauge isolated, not a real reading); Process 1.0E+1 Torr (top of range: chamber not pumped) | 03, 08 |
| Pumps / valves | MECH1 off (button reads "Start MECH1"); gauge isolation Closed; vent closed; all four MFC valves closed, flows 0 | 03 |
| Cooling water | Flow 0.00 L/min, 22.5 C (chiller not running) | 02, 03 |
| Gas screen labels | MFC01 Ar (200 sccm), MFC02 N2 (100), MFC03 O2 (20), MFC04 CF4 (50). No H2 label | 03 |
| Pressure control | Setpoint 1.0E-2 Torr, Disabled | 03 |
| Bias | Setpoint 20 W, output off, Pulse 30 Hz / 50 %, **RF Pulsing Off**, Auto Tune On (load 36 %, tune 35 %) | 02 |
| ICP | Setpoint 100 W, output off, Pulse 30 Hz / 50 %, **RF Pulsing Off**, Auto Tune On (load 50 %, tune 37 %) | 01 |
| Substrate | Setpoint 40.00 mm, current 40.00 mm, motor not enabled | 04 |
| Loaded recipe | `SiO2_30min_12.7nm*` (asterisk = unsaved changes), at step 0, not running | 05-07 |
| Alarms | WATER FLOW and GAS FLOW TRIPPED. SHELVED: OES COMM, WATER FLOW, WATER TEMP, GAS FLOW, DOOR. All ENABLED. Log shows WATER FLOW alarms 11-23, 11-24 (x2), 12-01 13:53 | 10 |
| Data log | Log Rate 60 spl/min, Log File `DATALOG_2026-12-02`, stop button shown (logging active). Graph Time Length 01:00:00, history from 08:30 | 08, 09 |
| PLASMICON OES graph | 12 series named "OES Channel" + Ar, Ar/Siox, CH-related, SiF candidate, Ar 1 reference, F 1 emission, F-2, H-alpha, H-beta, OH-related, CO-related2, CO-related1. All NaN. Right axis is DC Bias | 09 |
| OES Capture | Title "OES Capture - LR2B4.0 c.N 2568". Not scanning (Start Scan shown, Intensity NaN). Subtract Dark Current ticked; no background taken (Subtract Background greyed); Box Car off, window 1 px; Saturation Level 65535 | 11 |
| OES channels (table order) | Ar 1 reference 525.8/7 px; F-2 810.9/7; OH-related 777.0/7; F 1 emission 558.9/7; H-alpha 844.4/7; then H-beta, CO-related1, SiF candidate, CO-related2, CH-related, Ar, Ar/Siox all 179.8 nm / 1 px. All Average | 11 |

### Recipe as photographed (steps 0-24)
0 VE04 open; 1 VE01 open; 2 MFC01 = 5 sccm ("Set Ar Flow"); 3 MFC04 = 25 sccm; 4 wait MFC01 PV == 5; 5 Bias SV = 20 W; 6 wait MFC04 PV == 25; 7 **Bias output ON**; 8 wait Process Pressure == 0.01 Torr ("User closes GV1"); 9 PRES_CTL SV = 0.01 Torr; 10 **PID Enable TRUE**; 11-12 auto-tune ICP and bias; 13 ICP SV = 100 W; 14 ICP output ON; 15 **WaitFor 03:30.00 "Do process"**; 16 ICP off; 17 bias off; 18 PID off; 19-22 flows to 0 and wait; 23-24 VE01, VE04 closed.

## Discrepancies vs SOP Rev 5 / Session 1 plan

1. **Recipe is not the plan's recipe.** Plan and SOP name `SiO2_etch_10min_12.7nm min`; loaded is `SiO2_30min_12.7nm*` with a 3 min 30 s process step (name says 30 min) and unsaved edits. Setpoints do match the baseline (5 / 25 sccm, 10 mTorr, 20 W, 100 W).
2. **GV1 step number.** SOP says "step 06: USER close GV1"; here it is step 8.
3. **Bias before ICP.** Bias RF is enabled at step 7, at high vacuum, before throttling and 7 steps before ICP. Plasma may ignite during GV1 closing, so "plasma on" is not the same instant as the start of the timed step.
4. **No pulsing step.** The recipe never sets RF pulsing; the toggles are Off. "20 W bias @30 Hz" in the SOP / CLAUDE.md is at best the stored frequency value. Whether earlier runs were pulsed is unknown and cannot be recovered from the recipe.
5. **MFC01 identity.** SOP sections 4 and 5.8 (Rev 5): MFC01 = H2, Ar on MFC03 (20 sccm FS). Recipe and Appendix A (Rev 4): Ar 5 sccm on channel 1. Screen labels equal the factory calibration gases listed in SOP 5.8 (Ar, N2, O2, CF4), so they say nothing about plumbing. The gas on MFC01 is whatever the manifold valve selects.
6. **Channel names.** Plan, archive and CLAUDE.md say names must be exactly CH1..CH10. Evidence against: OES Capture holds 12 custom-named channels and PLASMICON's OES graph lists exactly the same 12 names and opens without error. The real constraint is that the two programs agree (consistent with SOP 5.7 / 5.9: crash happens when names change underneath graphed tags). Caveat: values were NaN (scan stopped), so live data under these names was not yet seen at photo time; confirmed or refuted at first Start Scan.
7. **Channel content.** Existing names already do not match their wavelengths (H-alpha at 844.4, OH-related at 777.0, F-2 at 810.9 which is an Ar line), and 7 of 12 rows sit at 179.8 nm / 1 px (unconfigured; probably the spectrometer's lower limit). Window is 7 px, not last quarter's 3.
8. **Spectrometer.** Title bar "LR2B4.0": ASEQ LR2-family, not Ocean Optics (SOP) and not LR1 (earlier guess).
9. **Data log name.** `DATALOG_YYYY-MM-DD` is real (LOGGING_QUESTIONS_RESOLVED called it a guess). Logging auto-started as the manual says.
10. **Login.** Admin is already active, so Data Log Config (plan E5) needs no extra access.

## Risks

| Risk | Why | Control |
|---|---|---|
| RF without cooling interlock | WATER FLOW / WATER TEMP are SHELVED; whether shelving also suppresses the "sources disabled" action is unknown (the 12-01 log line still says sources disabled) | Chiller on and >= 2.0 L/min before anything; unshelve the two water alarms for the run or watch flow every minute; restore as found |
| H2 into a CF4 plasma unintentionally | Recipe drives MFC01; Rev 5 says that line was H2 | H2 tank stays closed (not sufficient alone: line volume can feed 5 sccm for minutes); read and set the manifold (CH1 = Ar, CH4 = CF4; CH4 may be on Ar or closed after last power-down flush); in the first minute check 656.3 vs 750.3 nm and that F 703.4 / 685.6 are present |
| Overwriting a shared recipe | Asterisk + Save button | Save As only |
| PLASMICON graph crash | Name mismatch between programs | Never edit names; edit wavelengths with pumps off; verify graph before pump-down |
| Silent OES loss | OES COMM shelved | Check traces at each round |
| Wrong etch time base | Bias-first ignition; PID may raise CF4 flow | Log first-light time and step-15 start; photograph flows |
| Misread data later | Channel names will not describe wavelengths | Mapping table in `lab_sessions/LIVE_ADDENDUM_2026-12-02.md`, photo of Table View, note on run sheet |
| GAS FLOW alarm tripped at idle | Cause unknown (may clear on ACK) | ACK, record behaviour before and during gas flow |

## Decisions

- Run from a **Save As copy** `S1_SiO2_10min_2026-12-02`; only step 15 changed, to 10:00 for the ~110 nm oxide (plan rule: d0 <= 120 nm -> 10 min). Final value follows the Filmetrics reading.
- **RF pulsing stays Off** (as found; continuous bias). Recorded as a run condition. Pulsed bias is a later, separate experiment.
- **PID stays as the recipe has it** (on at step 10); photograph Pressure Control Config and actual flows.
- **Keep all 12 OES channel names**; re-point 10 rows to the plan wavelengths at 7 px Average, leave CO-related2 unused, H-beta optional at 777.0. Visible CO lines stay out of the channel list, as the literature review decided.
- **No H2 today**; CH1 must be confirmed as Ar at the manifold before pump-down.
- Leave the PLASMICON data log running as found.
- Follow-ups for SOP Rev 6: MFC/gas table, GV1 step number, pulsing statement, channel-name rule, spectrometer model, recipe names, alarm shelving state.
