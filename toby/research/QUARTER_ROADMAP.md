> **Current through S10 — 15 Dec v2.** Use the [revised roadmap and premortem](ENDPOINT_ROADMAP_S03_S10.md), [Session 3 plan](../lab_sessions/SESSION_3_PLAN.md) and [B1 check sheet](../recipes/B1_S03_LOCK.md). Earlier schedule retained for history.

# Quarter roadmap: 10 sessions to endpoint recipes and SOP Rev 6

Written 2026-12-01. Revise after every session; the plan for week N+1 depends on what week N showed.

## 1. The goal, and what counts as done

By the end of session 10:

1. A recipe and a written procedure for stopping a **blanket SiO2** etch at clear, verified by Filmetrics.
2. A recipe and a written procedure for **photoresist-patterned SiO2**, using the best method the tool supports.
3. A characterised entry for each other use people need the tool for (to be listed with the professor; see `QUESTIONS_FOR_STUDENT.md`).
4. **SOP Rev 6**, with the endpoint procedures, corrected logging instructions and a rewritten recipe-characterisation appendix.

### Three levels of "endpoint"

An automatic OES stop may not be achievable for every case. The project still succeeds if each use case reaches the highest level the evidence supports, and the SOP says which level it is.

| Level | What the user does | Needs |
|---|---|---|
| A. Automatic stop | Runs a recipe whose Wait For step ends the etch on an OES condition, with a fixed over-etch and an operator standing by | A signal reproduced in at least 3 runs; professor sign-off |
| B. Operator-called endpoint | Runs a fixed-time recipe, watches a named trace on the PLASMICON graph, and stops by hand when a described feature appears | A signal reproduced in at least 2 runs |
| C. Calibrated timed etch | Measures thickness, looks up the rate, runs thickness ÷ rate × over-etch factor, with OES logged as a health check | A rate measured on at least 3 runs with the flows recorded |

Honest outlook: Level A or B for blanket oxide is realistic. For resist-patterned oxide, Level C is the likely result and Level B a good one; Rev 4 already found the CO method failing with resist.

## 2. Ground rules for the quarter

1. **One recipe until the signal is found.** The approved baseline (CF4 25 / Ar 5 sccm, 10 mTorr, 100 W ICP, 20 W pulsed bias, 40 mm). No H2 and no recipe changes before the week 4 gate.
2. **Budget one run per session.** That is about 10 runs in total. Every run must answer a question written down beforehand.
3. **Every run:** 5-point Filmetrics before and after, OES disk log, process record (data log or photos), flows written down, first-run-of-day noted.
   - **Logging is self-serve.** The professor and technicians have been asked and do not know whether OES Capture can save full spectra continuously or how PLASMICON logs process parameters. Neither question goes back to staff. Each is settled by an in-lab test (Test A and Test B in `LOGGING_QUESTIONS_RESOLVED.md`, run in week 1's pump-down) and each has a fallback that needs no one: timed snapshots or clipboard exports for spectra; graph exports plus 5-minute photos for process data.
4. **No automatic stop without professor sign-off.** SOP Rev 5 restricts it, and that stays in force.
5. **One variable at a time.** If two things change between runs, the comparison is void.
6. **Data before documents.** One page of notes per session.
7. **The archive stays untouched.** New work lives in `2026_Winter_Directed_Study/`.

## 3. The questions, in the order they must be answered

| # | Question | Answered by | Needed for |
|---|---|---|---|
| Q1 | What is the baseline etch rate, and what flows produced it? | A partial etch with thickness and flows recorded | Sizing every later run |
| Q2 | Does any OES trace change at a verified clear? | An oxide run through clear | Everything |
| Q3 | Are the slow waves thickness fringes? | The oxide run compared with a bare-silicon run | Choosing fringe or chemistry method |
| Q4 | Does the signal repeat? | A second and third through-clear run | Levels A and B |
| Q5 | How much do rate and signal move with the PID flow and the chamber state? | Comparing runs using the recorded flows and the nitrogen and hydrogen channels | Thresholds, SOP cautions |
| Q6 | Can PLASMICON's Wait For expression do the job safely? | A dry test with no gas and no RF, then an attended run | Level A |
| Q7 | What does resist do to the rate and the signal? | A blanket-resist run, then a patterned run | The resist-on-oxide procedure |

## 4. Week by week

"Week" means session number. The calendar will slip around breaks and tool downtime; the order should not.

### Week 1: first documented baseline run

- **In the lab:** `../lab_sessions/SESSION_1_PLAN.md`. One oxide wafer, fixed time, everything recorded.
- **Success:** thickness before and after at 5 points; plasma on and off times; flows recorded; OES disk log saved; pump-down and spin-down times known. Logging tests done during pump-down: Test A (spectrometer model read from the Device field; menus checked for any continuous full-spectrum option; snapshot and clipboard-export pace timed) and Test B Parts 1 and 3 (PLASMICON data-log file found and its header photographed; OES disk-log row spacing checked before and after snapshots).
- **Homework:** plot all ten channels against time. Compute CH6/CH1, CH5/CH1, CH3/CH2, CH4/CH2. Compare the snapshots at start, middle and end. Compute the rate, or the lower bound if it cleared. Update `QUESTIONS_FOR_STUDENT.md` answers.

### Week 2: whichever of rate or clear week 1 did not give

- **If week 1 cleared:** run a **bare silicon wafer** for 10 minutes with the same recipe and OES settings. This is the control: it shows which slow changes happen with no oxide at all.
- **If week 1 did not clear:** run a second oxide wafer through clear, with the time set to 1.3 × thickness ÷ the week 1 rate.
- **During pump-down:** act on the week 1 test results. Follow whichever row applies; none of them needs staff to explain anything.
  - *Data-log header already had pressure, flows, RF and DC bias:* nothing to do. Start a new Log File name per run.
  - *Columns missing, and you have an Administrator-level login you may use:* add pressure, MFC flows, RF forward and reflected, and DC bias yourself (`LOGGING_QUESTIONS_RESOLVED.md`, Question B, Part 2, steps 5 to 7). Run 2 minutes, check the new columns, put the Log Rate back.
  - *Columns missing and no such login:* adopt fallbacks 1 and 4 from that file as the standing routine: export the Pressure, RF Power, Gas Flow and OES graphs every 20 minutes and at the end of the run, and photograph the Gas, ICP and Bias screens every 5 minutes (DC bias is only on the Bias screen).
  - *Test A found a spectrum-logging option:* turn it on for 2 minutes and see whether a file grows. *Found none (expected):* keep timed snapshots, and add clipboard exports if they were faster.
  - *Snapshots stalled the OES disk log in week 1:* repeat the row-spacing check once with a freshly started OES Capture (started before any pump is on).
  - Look in the Expression Builder's tag list for anything like a step timer; write down what is there.
- **Success:** Q1 answered, and either Q2 attempted or the control in hand. Process data is recorded every run, by the data log or by the export-and-photo routine, and which one is written down.

### Week 3: complete the pair

- **In the lab:** the run week 2 did not do (through-clear oxide, or bare-silicon control).
- **Success:** you hold one verified through-clear oxide trace, one bare-silicon trace and a measured rate.
- **Homework:** the oxide-minus-silicon comparison. Decide the candidate signal. Fix the channel list and exposure for the rest of the quarter. Read the one unread archive paper (`OES_diagnostics_as_a_universal_technique_to_contro.pdf`).

### Week 4: repeat the clear. Then the gate.

- **In the lab:** a second through-clear oxide run, same everything.
- **Success:** the candidate feature appears again, at a time that scales with thickness ÷ rate.

> **Gate 1 (after week 4). Decide with the professor.**
> - **Signal repeats** (same feature in both runs, clearly larger than the wobble in the bare-silicon control): go for Level A on blanket oxide. Continue to week 5 as written.
> - **Waves are present but there is no clean "stop":** go for Level B using fringe counting (each full cycle of a channel is a known thickness), and Level C as the written fallback.
> - **Nothing repeats:** Level C for all uses. Spend weeks 5 and 6 on rate repeatability (three more timed runs with flows recorded) and on one approved change that might raise the signal: longer exposure, or a professor-approved recipe copy that keeps the PID flow multiplier near 1.
> - **Tool down or fewer than two through-clear runs:** slide everything one week and drop the week 9 item first.

### Week 5: design the detection rule and dry-test the recipe engine

- **Homework before the session:** on the recorded traces, tune a rule offline. Starting values from the literature review: 5 to 10 s smoothing; normalise to the 60 to 120 s window; arm at 60% of the predicted clear time; threshold on level or slope; 5 to 10 s persistence; hard stop at 1.3 to 1.5 × the predicted time. The rule must fire on both through-clear runs and must not fire on the bare-silicon run or on the first 60% of any run.
- **In the lab, part 1 (no gas, no RF, professor sign-off):** build a recipe **copy** with only Wait For steps and a Notify, and check that an Expression on CH1..CH10 behaves as the manual says. This tests the software with nothing at risk.
- **In the lab, part 2:** a third through-clear oxide run at fixed time. Afterwards, check when the rule would have fired ("shadow mode").
- **Success:** the rule fires within the over-etch allowance on all three runs offline; the expression engine behaves in the dry test.

How the rule maps onto PLASMICON, which has no filters, latches or timeouts [manual pp. 50 to 53]:

1. Wait For Duration (the arming delay).
2. Wait For Expression (the condition).
3. Wait For Duration, about 3 s.
4. Wait For the same Expression again (this repeat is the persistence check).
5. Wait For Duration (fixed over-etch).

Smoothing comes from scan averaging in OES Capture. There is no documented maximum-time term, so **the operator with a stopwatch is the hard stop**, at 1.3 × the predicted time, every time.

### Week 6: first attended automatic stop on blanket oxide

- **Only if** Gate 1 chose Level A, the week 5 checks passed, and the professor has signed off the recipe copy.
- **In the lab:** one oxide wafer, automatic stop armed, you standing by with the stopwatch.
- **Success:** the recipe stops by itself; Filmetrics shows clear at all 5 points; total time is within 1.3 × the predicted clear time.
- **If Level B or C was chosen:** run the written operator procedure instead, exactly as a new user would.
- **Outside the session this week:** coat and pattern the resist wafers (blanket resist on silicon; patterned resist on oxide). Measure resist thickness.

### Week 7: blanket resist

- **In the lab:** one blanket-resist wafer, baseline recipe, 5 to 10 minutes, fixed time. Resist thickness before and after.
- **Success:** a resist etch rate and selectivity to oxide; snapshots showing which lines resist adds (watch CH9, CH10, CH5 against CH1).
- **Homework:** work out how much the resist signal would swamp the oxide signal at your pattern's open area.

### Week 8: resist-patterned oxide through clear

- **In the lab:** one patterned wafer, fixed time set from the measured rates, run through clear in the open areas.
- **Success:** oxide cleared in the open areas (Filmetrics on a large open pad, or step height after strip); resist survived; the OES record saved.
- **Homework:** subtract the blanket-resist trace from the patterned trace and look for the oxide signal.

> **Gate 2 (after week 8).** Is there a usable signal with resist present? If yes, write a Level B procedure and, if time allows, test it in week 9. If no, the resist-on-oxide entry is Level C: measured thickness, measured rate, stated over-etch, OES logged as a health check. Say so plainly in the SOP.

### Week 9: validation and the "other uses"

- **In the lab:** the most valuable remaining run. In priority order: a repeat automatic stop on blanket oxide; a second patterned wafer; a characterisation run for another use the professor names.
- **Also:** have someone who did not write it follow the draft Rev 6 endpoint section while you watch and say nothing. Fix every place they hesitate.
- **Success:** draft Rev 6 sent to the professor with a list of open items.

### Week 10: buffer, final run, hand-over

- **In the lab:** whatever slipped. If nothing slipped, one last confirmation run from the final SOP text.
- **Success:** SOP Rev 6 final; recipes saved under clear names; all data in `data/` with a one-page index; a short list of what the next student should do.

## 5. Wafers and other needs

| Need | For | By |
|---|---|---|
| About 5 blanket oxide wafers of known, similar thickness | Weeks 1 to 6 | Now |
| 1 or 2 bare silicon wafers | Control run; F20 reference | Week 2 |
| 1 blanket-resist wafer, 2 patterned-resist-on-oxide wafers | Weeks 7 to 9 | Made in week 6 |
| Administrator-level login (access only; optional, since graph exports plus photos replace it) | Adding data-log channels | Week 2 |
| Professor sign-off | Dry test (week 5), automatic stop (week 6) | Ask in week 4 |
| A way to measure etched depth with resist (profilometer?) | Weeks 8 and 9 | Ask now |

## 6. Confounds, and how each is handled

| Confound | Handling this quarter |
|---|---|
| Chamber seasoning | No extra plasma is added. Every run follows a vent, so every run is a "first run". Record hours since the last vent and last plasma, who used the tool before you if known, and CH8/CH1 and CH9/CH1 at one minute. Treat the first 1 to 2 minutes of every run as unsteady. |
| Pressure PID and GV1 | PID stays on. Record the CF4 and Ar flow readings every run. Compare only runs within about 2 sccm. Possible later change, on a recipe copy and only with professor approval: make the GV1 hand-off pressure equal to the PID setpoint, or add Ar to the MFC Selection so the mixture stays fixed. |
| Plasma brightness state | Record CH1 counts per 100 ms of exposure for every run. If it differs by more than about 2 × between runs at the same recipe, flag the run. |
| Air and water after venting | Same pump-down routine every time; record the time from turbo NORMAL to recipe start and the base pressure. Watch CH8. |
| Thickness fringes | Use same-colour ratios for chemistry; use blue-over-red ratios to see the fringes; always have the bare-silicon control. |
| Pulsed bias | Exposure is a multiple of 33.3 ms (500 ms is 15 pulses at 30 Hz). Record frequency and duty. |
| Centre-to-edge rate difference | Always 5 points. Define clear as all 5. Expect the OES transition to smear over minutes. |
| Chiller | Check flow and temperature before every pump-down. Note any alarm. |

## 7. SOP Rev 6 update plan

Work only on copies in `2026_Winter_Directed_Study/sop_drafts/` (start from `SOP_working_copy_start.docx`). Keep a change log at the top of the draft. Corrections that touch pump or valve procedure go in only after the professor rules on them.

| Section of Rev 5 | Change | Evidence | Status |
|---|---|---|---|
| Title block | Clean up the revision line (reads "54", mixed dates and authors) | SOP text | Ready |
| 2.2 and "How to unload the wafer" | Resolve the AV2 contradiction during turbo spin-down | SOP text | Needs professor |
| Pumping sequence | State which gauge is read at 5e-4 Torr; confirm the threshold against the manual's 1 mTorr | Manual pp. 54, 55 | Needs professor |
| Post-process purge | Give valve states and which MFC carries the 50 sccm | SOP ambiguity | Needs professor |
| Required Equipment | Spectrometer maker and model as read from the Device field (expected ASEQ Instruments, not Ocean Optics) | `LOGGING_QUESTIONS_RESOLVED.md`, Test A step 1 | After week 1 |
| Gas line list, Appendix A gas list, manifold step | One consistent table from the Gas Config photo | Week 1 photo | After week 1 |
| Software definitions: gauges | PRES1 type and useful range | Manual gauge table | Needs check on tool |
| Graphing screen | Logged channels come from Data Log Config (Administrator); default folder; 600 samples/min maximum; graphs are rolling buffers; never press OK in Graph Page Setup mid-session | Manual pp. 43 to 46; own Test B | After week 1 test (week 2 if channels are added) |
| OES software section | Trend View holds 3,600 points (not "30 minutes"); the disk log is continuous and appends, so use a new file name per run; full spectra are saved only as snapshots or scope exports (unless Test A finds otherwise); background must be retaken when exposure changes; do not edit the saturation threshold during a run; do channel edits with pumps off | OES manual; `RUN_1.csv` | After week 1 |
| OES channel table | The final CH1..CH10 list with typed wavelengths, window, mode, exposure | Weeks 1 to 3 | After week 3 |
| "How to run the process" | Per-run logging routine; the 5-minute round; record flows after the PID engages | Week 1 experience | After week 2 |
| New section: endpoint for blanket SiO2 | The Level A, B or C procedure with its evidence | Weeks 4 to 6 | After week 6 |
| New section: resist-patterned SiO2 | The procedure at the level reached, stated plainly | Weeks 7 to 9 | After week 8 |
| Troubleshooting | Nitrogen bands in the spectrum; plasma dropout; brightness jump; OES log slowdown | Archive plus this quarter | Rolling |
| Appendix A | Replace anecdotal rates with a table: recipe, date, flows as run, thickness before and after, rate at centre and edge, number of runs | This quarter's runs | After week 6 |
| Appendix B short flows | Regenerate from the corrected main text | | Week 9 |
| Restrictions | Keep "automatic endpoint restricted" unless Level A is signed off; then state the conditions | Gate 1 | Week 9 |

Review points: send the professor the list of "Needs professor" items after week 1; a draft of the logging and OES sections after week 3; the full draft in week 9.

## 8. Main risks to the quarter

| Risk | Sign | Response |
|---|---|---|
| Tool downtime (it happened last quarter) | Turbo or chiller fault | Two buffer weeks are built in (9 and 10 are the first to give). Use dead sessions for the dry test, Filmetrics work and SOP edits. |
| No OES signal at clear | Flat traces through a verified clear | Level C is a complete deliverable. Decide at Gate 1, not in week 9. |
| Rate not repeatable | Runs at "the same" recipe differ by more than about 20% | Use the recorded flows and brightness number to find out why before trying to endpoint. |
| Process data never logs | Data-log file lacks the columns and there is no Administrator access | Photos every 5 minutes plus graph exports are sufficient for this project. No staff input needed. |
| No continuous full-spectrum capture | Test A finds no such menu item (expected) | Timed snapshots every 2 to 5 minutes, or clipboard exports. Enough to pick lines; the ten channels carry the time record. |
| Resist swamps everything | Week 7 shows resist lines dwarf oxide lines | Level C for resist; say so. |
| Scope creep | A new recipe or gas appears before Gate 1 | Refer to rule 1. |
