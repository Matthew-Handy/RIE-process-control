# Session 3 plan review: data, physics and decisions (16 Dec 2026)

Scope: the numbers, the choice of experiment, the duration, what to watch and how to read the result. The procedure (SOP, manual, clicks) is being checked separately and is not covered here.

Everything numerical was recomputed from the raw files in `Session 1 12-2-26/`, `Session 2/` and `data/2026-12-09_W2_before_after_map.csv` with new code (`load.py`, `compute.py`, `predict.py`, `figs.py`; logs `compute_log.txt`, `predict_log.txt`; `results.json`). No code from the 15 Dec audit was run or imported.

Tags: **[data]** recomputed from files. **[inference]** a deduction that could be wrong. **[guess]** no data behind it.

## Verdict in five lines

1. Re-etching W2 is the right experiment. Keep it.
2. Run **5:00 (300 s)**, not 4:30. At 4:30 two of the four ways the Session 1 event could be a "chamber clock" run off the end of the trace.
3. The plan's arithmetic is mostly right. Three numbers are misleading (66.52 s, the old 0.003 sccm, "exactly 120 s") and the 451/420 question is not worth a slot.
4. Watch three raw channels, not ratios: 703.4 and 685.3 fall by about 20 %, 387.2 turns from falling to rising. Expected at about 85 to 135 s.
5. About two thirds of the 15 Dec plan is not needed on the day. Four things that are needed are missing or buried.

## 1. Are the numbers right?

| Item | Plan / audit says | Recomputed | Verdict |
|---|---|---|---|
| S2 removal | 91.26 nm (5 sites), 90.41 (9) | same; site SD 3.6 nm, SEM 1.2 nm | correct [data] |
| S2 plasma time | "exactly 120 s" (S2_ANALYSIS s.1, s.3) | RF graph has no off edge; OES light lasted between 120.0 and 123.0 s | "exactly" is unsupported; the 15 Dec audit already says so |
| S2 rate | 45.6 nm/min | **45.2 nm/min** (9 sites, 120 s); 44.5 if 122 s. Site scatter ±0.6 (SEM). F20 error not quantified (one fit score reported, 0.795; no fresh baseline) | use **45 ± 2 nm/min** [data + guess on F20]. It is an average over 0 to 120 s including start-up |
| W2 clear, mean | 101 s | 102 s (each site at its own rate), 102 s (wafer-mean rate) | correct |
| W2 clear, range | 90.7 to 119.5 s | same. With ±2 nm reading error per F20 value: first site 81 to 95 s, last site 111 to 134 s (95 % ranges) | correct but too narrow as written |
| Range at 80 % rate | 113 to 149 s | same. With a 20 % (1 SD) rate uncertainty: first site 63 to 146 s, last site 86 to 200 s; last site later than 150 s in 18 % of draws, later than 188 s in 4 % | the "20 %" is a scenario, not a measured uncertainty [guess] |
| S1 event window | 188 to 226 s | ramp fits: 703.4 189 to 226; 387.2 189 to 226; 685.3 190 to 232 | correct [data] |
| S1 event size | ratios -23.1 %, -22.3 %, +54.1 % | -23.0 %, -22.8 %, +53.9 % (30 s medians each side). Raw counts: 703.4 -645 (-23 %), 685.3 -568 (-20 %), 387.2 +5,805 (+66 %), 706.9 -0.4 %, 750.6 +3 % | correct. "+54 %" (ratio to 336.9) and "+61 to 67 %" (raw 387.2) are different quantities, not a conflict |
| Rule A/B call on S1 | 207.82 s | 207.82 s (condition first held from 201.82 s). 8 % rule 203.32; 15 % rule 215.32 | correct |
| "66.52 s" on S2 | AUDIT.md "Most consequential finding" and Q7; roadmap Q8 | 66.52 s is reproduced, but the S2 ratio was already below the S1 cutoff (0.7173) from 3.5 s and stayed below it through the whole armed period, climbing back up to it only at about 118 s (max 0.7172; the margin there is smaller than the noise). 66.52 = arming at 60.52 s + 6 s hold. Armed at 30 s it "calls" at 36.5 s | **misleading number.** Conclusion (never carry an absolute cutoff between days) is right. Figure 3 |
| 451/420 cancellation | 451 -27.1 %, 420 -26.6 %, ratio -0.66 % | same; correlation of the two 0.998 | numbers correct; the question built on them is weak (below) |
| Leak conversion | AUDIT Q15: 0.20 sccm at an assumed 20 L. S2_ANALYSIS s.5: 0.003 sccm. Notebook 12-09 line 47: 0.002 sccm | slope 1.268e-4 Torr/s; 1 sccm = 0.01267 Torr L/s; **0.20 sccm per 20 L, i.e. 0.010 sccm per litre of chamber** | AUDIT is right. S2_ANALYSIS and the notebook are wrong by about 70 times. "Negligible" does not follow |

Other points found while recomputing:

- **Rule A will call late or not at all on Session 3** [data + inference]. In S2 the 703.4/706.9 ratio was still climbing: 0.649 at 30 to 60 s, 0.700 at 100 to 120 s. Rule A takes its baseline at 30 to 60 s, so it needs a 16.5 % fall from the later level. The S1 event was 19 % in that ratio. Putting the S1 step onto the S2 trace: rule A calls 31 to 34 s after the step starts (the step is 38 s long), a step three quarters the size is called only at the very end, and a half-size step is missed by A and C. Rule C's fixed 0.22 cutoff does not transfer at all (S2 sat at 0.39 to 0.44; S1 sat at 0.23 to 0.32 before its event). Table: `injection_replay.csv`. Scoring A/B/C on the day adds nothing; do it afterwards.
- **The 451/420 question** (plan "New measurement question"; BREAKTHROUGH section 1). S1 has no 451 nm channel, so it cannot be tested on the only event we have. Nearest check: across the S1 event 420.0 moved -1.7 % and 439.4 +6.8 %. The blue channels barely respond to the event. So 451/420 staying flat would say nothing either way [inference]. Both are logged anyway. Drop it as a session goal.
- **The leak matters for the channel we rely on** [inference]. 0.2 sccm per 20 L is about 0.7 % of the 30.6 sccm feed. If it is air, it supplies the nitrogen that the 336.9 and 387.2 nm windows respond to. The 336.9 window was half as bright in S2 as in S1. Expect the size of the 387.2 rise to vary from day to day. Chamber volume, gas type and source (air leak, outgassing, or leak-through of a gas valve) are unknown.
- **420 nm is near the ceiling for the first 3 s** [data]: 63,088 counts on disk (7-pixel average), 65,145 in the PLASMICON graph. It is at 35,000 by 30 s. No decision uses it. Do not change the exposure.
- **The PLASMICON OES graph is not a backup for the fluorine channels** [data]. In the S2 export, "F 1 emission", "F-2", "H-beta" and "CO-related1" have zero rows; "Ar" has 4, "H-alpha" 11. Cause unknown. The OES Capture disk log was the only record of 703.4 and 685.3 on 12-09.

Not checked: the F20 readings themselves (student-reported), site registration between the before and after maps, the SESSION_3_PACKET.pdf, and every claim about recipe steps, tags or the manual. Audit numbers I did not recompute because the plan does not rest on them: the 584.32 s late re-arm, the 230.32 s two-ratio rule, the 205.8 s Trend resampling, the pressure SD comparison (AUDIT Q12) and the PID fit (Q13).

## 2. Is re-etching W2 the best use of the run?

Yes. [inference from the numbers above]

| Option | What it can show | Weakness |
|---|---|---|
| **Re-etch W2 (77 nm left)** | Clear is predicted at 85 to 135 s. The S1 event sat at 189 to 232 s. The two are separated by a clear minute. S2 already showed that nothing happens at 0 to 120 s on this wafer when the oxide is thick, so S2 is the control for the early window. After W2 clears it is bare silicon, so the rest of the run is a built-in bare-silicon control for the late window. | Second plasma on a wafer that was vented and stored a week (fluorocarbon film, start-up transient). One shot: W2 cannot be repeated |
| Fresh oxide wafer (about 168 nm) | A clean trace and a second rate | Predicted clear about 222 s (213 to 229 across the sites at the Dec 9 rate), on top of the S1 window. It cannot separate "the film cleared" from "the chamber did something at about 200 s". Uses one of about five wafers |
| Bare-Si control | Whether the 189 to 232 s event happens with no oxide | One-sided. Whatever the result, there is still no clear seen under B1. W2 gives most of this for free after it clears |

The older plans (S2_ANALYSIS section 7; EXPERIMENT_SERIES Session 3) chose the same experiment for the same reason. The 15 Dec plan did not change the physics, only the wrapping.

Supporting evidence that was not in the plan [data + inference]: the S2 rate puts the S1 wafer's clear at 197 to 200 s (192 to 205 for 145 to 152 nm), inside the S1 ramp. If the S1 event was the clear, the two sessions agree on the rate to within about 12 % (S1 rate 0.88 to 1.06 times S2, for a clear anywhere in the 188 to 226 s ramp), and the 166 s bias-only phase removed little. This makes "the event was the clear" clearly the leading explanation. It is still one event.

## 3. Is 270 s right?

Close, but 300 s is better. [data for the windows; inference for which clocks are plausible]

The plan protects only the window "188 to 226 s after ICP on". Session 1 differed from B1 in what came before the ICP: 166 s of bias-only plasma and 183 s of gas flow (B1: none and 138 s). If the S1 event was a chamber effect, the time it reappears depends on which clock the chamber follows:

| If the chamber effect follows... | S1 event lands in Session 3 at | Trace left after it: 4:00 / 4:30 / 5:00 |
|---|---|---|
| time since ICP on | 189 to 232 s | 8 / 38 / 68 s |
| RF energy delivered (bias-only phase counted at 20 W) | 217 to 260 s | cut / 10 / 40 s |
| time since gas on | 234 to 277 s | cut / cut / 23 s |
| time with any plasma on | 355 to 398 s | cut / cut / cut |

- **4:00 or shorter**: sees the predicted clear, but cannot say "nothing happened later". A 2:30 to 3:00 run would lose the built-in silicon control entirely.
- **4:30 (plan)**: covers the ICP clock only. An event on the gas clock would be cut in half at the end of the run and could be mistaken for shutdown.
- **5:00 (recommended)**: covers three of the four clocks with at least 23 s of flat trace afterwards. Only the gas-on row strictly needs the extra 30 s; 4:30 covers the energy row with 10 s to spare, which is thin. Cost: 30 s more silicon etching on a sacrificial wafer. Session 1 ran 830 s at the same powers.
- **7:00** would cover the last clock. Not recommended: that clock matters only if nothing at all is seen by 300 s, and that outcome sends Session 4 to a fresh wafer anyway.

If 5:00 cannot be approved in time, 4:30 is acceptable; write down that the gas-clock window was not covered.

Places where 270 s is written, so a change is made consistently: `SESSION_3_PLAN.md` lines 5 and 22; `B1_S03_LOCK.md` step 15 (04:30.00), the copy name `B1_S03_W2_270s_v2`, and its "added 150 s, 62.5 and 12.5 cm3, 18 kJ" (at 300 s: 180 s, 75 and 15 cm3, 21.6 kJ); `packet.py` lines 52 and 78.

A later S1-style feature would look the same as the first one (703.4 and 685.3 down about 20 %, 387.2 up 30 to 70 %, over about 40 s), but with silicon already exposed for a minute or more.

**Silicon overetch.** Exposure after local clear: 151 to 179 s at 4:30, 181 to 209 s at 5:00 (121 to 187 s if the rate is 20 % low). Depth is not known. If silicon etches at 20 to 90 nm/min in this plasma [guess; oxide-to-silicon selectivity between 2:1 and 1:2, not measured here], that is roughly 60 to 300 nm. W2 has no masked step, so the depth cannot be measured afterwards. It only matters because W2 is then finished as an oxide sample.

## 4. What to watch live

Use raw counts of three channels. Numbers are from S2 (same wafer, same recipe) with the S1 step applied. Figure 2.

| Time after ICP on | 703.4 "F 1 emission" | 685.3 "F-2" | 387.2 "CH-related" | Meaning |
|---|---|---|---|---|
| 0 to 60 s | falls 3,800 to 2,600 | falls 3,100 to 2,250 | falls 16,000 to 6,800 | Start-up. Happened in S2 with no clear. **Ignore.** |
| 60 to 85 s | about 2,500, flat | about 2,200, flat | about 6,300, falling about 17 counts/s | Reference level. Write the three numbers down at 70 s |
| No clear (as S2) | creeps **up** about 4 %/min | creeps up about 6 %/min | keeps **falling** about 17 %/min | Oxide still there |
| Clear, expected to start 85 to 95 s and end 120 to 135 s | falls about 600 counts to about 1,950 (-24 %) | falls about 480 to about 1,770 (-22 %) | stops falling and **rises about 4,000** to about 9,600 (+70 %; S1 was +5,800) | The event. About 40 s long: -17 counts/s on 703.4, +100 counts/s on 387.2 |
| After | flat | flat | flat or slowly falling | Bare silicon |
| 189 to 277 s | watch for a second step of the same kind | | | Chamber-clock windows |

- **Rule of thumb for "it happened"**: 703.4 at least 15 % (about 375 counts) below its 70 s value **and** 387.2 at least 30 % above its lowest value, both lasting 30 s or more. Sample-to-sample noise is about 22 counts on 703.4 and 35 on 387.2, so this is far outside noise. [data for noise; inference for the thresholds]
- **Why both signs are needed**: start-up alone drops 703.4 by 21 % between 20 s and 75 s. If the wafer clears early (before about 75 s, which needs a rate 30 % above Session 2), the fluorine fall hides inside start-up. 387.2 is the tie-breaker because start-up pushes it down and the event pushes it up.
- **Do not expect a sharper step than S1.** The nine W2 sites span 29 s of clear time (21 to 47 s with reading error); the S1 ramp was 37 to 42 s. Same shape, about a minute and a half earlier.
- Absolute levels move 0 to 20 % between days (703.4 was within 1 % between S1 and S2; 685.3 was 16 % lower in S2). Read changes against the day's own 70 s values.
- The fluorine channels are about a tenth the height of 420 nm on a shared axis. A 600-count fall may not be visible on the trend. 387.2 is. Reading the three numbers from the table every 30 s and writing them down is the reliable method.
- Blue channels (420, 439.4, 451): the S1 "fringe minima" correspond to 70 to 42 nm of oxide, which W2 passes at 9 to 46 s, inside start-up. Nothing to read live. [inference]
- This is a timed run. Nothing seen on the screen changes the stop time.

## 5. What to drop and what to add

**Not needed for this session** (none of it changes what the one run can show):
- Ellipsometer, profilometer, AFM, step-height standard, mask planning, witness and paired-step worksheets (`witness.py`, `paired_steps.py`): W2 is unmasked and cannot give a silicon loss. (Plan "Before the slot"; SESSION_3_CONTROL_ASSIGNMENT; BREAKTHROUGH sections 2 to 4.)
- Recipe-tag inventory, software versions, vendor questions, non-actuating controller tests (plan "Protect the one chance", last bullet; roadmap "Implementation path"). Automation is not credible until an endpoint has been seen under B1.
- Scoring rules A, B, C and "freezing" them; the 451/420 comparison; blinded verdicts; signed predictions; the one-page memo.
- The operator / student / lead split. The plan and the control assignment are written for a lead plus a second student. I could not verify who will be present. If one person runs the session, ignore the split. If a second person is there, give them two jobs only: the F20 maps, and writing down the three channel values every 30 s during the run.
- Repeat readings at four sites with reseating. A plain nine-point map with fit scores is more useful.

**Missing or buried, and needed:**
1. **The two logs that failed before.** Start the PLASMICON DATALOG (green toggle) and confirm the file grows before Run; it is the only source of RF on/off times and pressure. Start a new OES Capture disk log; it is the only reliable record of the fluorine channels. Before Run, confirm 703.4 and 685.3 show live numbers in both.
2. **F20 basics**: fresh baseline, a bare-Si reference in the same sitting, all nine W2 sites **with the fit score for each**, before and after. The before-map sets the predicted clear times; W2 has sat a week. Add a photo of the wafer colour before and after in the same light (about 77 nm oxide is tan to brown; bare silicon is grey).
3. **Numbers to watch**: the plan gives time windows but no channel, direction or size. Use section 4.
4. **Written times on the tool PC clock**: Run pressed, ICP on, any visible change, RF off. Photograph the Biasing screen (DC bias) once during the run.
5. **Trend View export straight after RF off** (30 min buffer), then copy the OES disk log and DATALOG.
6. Optional: one full-spectrum save in the last 15 s of the run. If it disturbs the log, nothing after it matters.

## 6. Decision table

"Event" = section 4 rule of thumb. All times after ICP on.

| What the trace shows | After-map (F20, colour) | Conclusion | Session 4 |
|---|---|---|---|
| **A.** One event centred 85 to 135 s, nothing later | below the F20 floor (about 15 nm), grey | The S1 event was the oxide clear, and it moved with thickness. Rate check: mean thickness from the new before-map divided by the event midpoint. Strong, two wafers. | Fresh oxide wafer through clear (predict 168 nm / rate, about 220 s; run about 5:30), predicted time written down first |
| **B.** One event at 189 to 277 s only | below the F20 floor | Most likely the event follows the chamber, not the film, and the wafer cleared with no optical sign. **Loophole this run cannot close:** a re-etch at about half the Dec 9 rate would clear at 181 to 239 s and give the same picture. | Bare-Si first run, 5:00. If the event repeats with no oxide, it is the chamber. Save full spectra to look for another line |
| **C.** One event at 189 to 277 s only | oxide left (over about 20 nm) | **Ambiguous.** The re-etch was much slower than Session 2 (surface film, restart) or the map is wrong. | Fresh oxide wafer through clear |
| **D.** Two events, early and late | below the F20 floor | Early one is probably the clear; late one is a chamber effect that can imitate it. **Ambiguous** about S1. | Bare-Si first run, 5:00: does the late one repeat with no oxide? |
| **E.** One event centred 135 to 189 s | below the F20 floor | **Ambiguous.** Either the rate was 25 to 45 % below Session 2 or the chamber clock ran early. This run cannot separate them. | Bare-Si first run, 5:00 |
| **F.** Fluorine fall before about 75 s, merging with start-up | below the F20 floor | **Ambiguous** unless 387.2 clearly turns upward at the same time. | Fresh oxide wafer through clear |
| **G.** Only one of the two signs (F falls or 387.2 rises) | any | Candidate only. The 387.2 size depends on nitrogen in the chamber. | Fresh oxide wafer through clear, full spectra saved |
| **H.** No event to 300 s | oxide left, measurable | Etch nearly stopped on the re-etched surface. Rate from the map. | Fresh oxide wafer through clear |
| **I.** No event to 300 s | below the F20 floor | **Ambiguous.** B1 clears oxide with no signature in these channels, or the event needs something S1 had (flow ramp, more nitrogen, long plasma time). "F20 reads 0" means under about 15 nm, not zero. | Fresh oxide wafer through clear, 6:00, full spectra |
| **J.** Log lost or times not recoverable | any | Inconclusive. W2 is spent. | Fresh oxide wafer; the clear will fall on the S1 window, a weaker test |

Outcome A is the one clean result and the most likely [inference]. B is nearly clean (one loophole, closed by the Session 4 it leads to). C, D, E, F and I are ambiguous and say so.

## Figures

- `fig1_W2_clear_times_vs_windows.png`: per-site predicted clear times, the S1 event windows and the 4:00 / 4:30 / 5:00 options.
- `fig2_what_to_watch.png`: the three channels, S1 and S2 actual traces and the expected Session 3 trace.
- `fig3_ratio_level_and_cutoffs.png`: why a cutoff does not transfer and why rule A needs a 16.5 % fall.
