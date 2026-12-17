# Session 1 plan (2026-12-02): one oxide wafer, one pump-down, one fixed-time run

Tool: Plasmionique FLRIE300-C, MiNDs M138. Metrology: Filmetrics F20.
Written for someone who has run the tool about six times and does not have the SOP memorised.

**This plan never replaces the SOP.** For every pump, valve, vent and gas action, follow SOP Rev 5 and your supervisor. Where this plan and the SOP disagree, the SOP wins. Items marked **[VERIFY]** are things to ask the professor or technician; do not decide them yourself.

**Two things are deliberately not [VERIFY] items:** whether OES Capture can save full spectra continuously, and how to log process parameters in PLASMICON. You have already asked, and the professor and technicians do not know. You settle both yourself during pump-down (block E, about 20 minutes in total, no gas and no plasma), and each has a fallback already built into this plan. Background: `../research/LOGGING_QUESTIONS_RESOLVED.md`.

## 1. What tomorrow is for

One sentence: etch one blanket-oxide wafer with the approved baseline recipe for a fixed time, with thickness measured before and after, while recording everything that last quarter failed to record.

You will leave with one of two results. Both are good.

| Outcome | What you get |
|---|---|
| The oxide clears | The first OES record on this tool of a run through a verified clear |
| The oxide does not clear | The first properly documented etch rate for the baseline recipe |

Either way you also get: pump-down and spin-down times, proof of what the recipe really contains, a working logging routine, and your own answers to the two logging questions nobody in the lab could answer (is there continuous full-spectrum capture; what does PLASMICON log to disk), including whether snapshots disturb the OES log.

**Tomorrow you will not:** use H2, enable any automatic stop, run `OES_RIE_Test`, add a Wait For expression, change PID settings, or run a second recipe.

Two ideas were considered and set aside for tomorrow:
- **Several runs on one pump-down.** There is no load lock, so changing wafers means a vent and a full pump-down. Splitting one wafer's etch into several plasma runs would add start-up transients and recipe edits without adding a thickness measurement. One continuous run is cleaner.
- **A separate seasoning plasma.** That would be a new procedure and needs the professor's approval. Instead, this is the first run of the day and you record it as such, with two chamber-state numbers (section 10). Be aware the result is tied to that chamber state.

**Realistic expectation:** exactly one pump-down and one continuous run fit in 3 hours. If pump-down runs long, the plan drops to the unedited 10-minute recipe. That is still a success.

## 2. Tonight (20 minutes)

1. Print section 12 (quick card) and section 13 (run sheet).
2. Pack: USB stick, phone (camera and timer), pen, this plan, both kinds of wafer.
3. Send the professor the five questions in section 11A. The first one affects shutdown tomorrow. Do not re-ask the two logging questions; block E settles them.
4. Answer what you can in `../research/QUESTIONS_FOR_STUDENT.md` (the top six change tomorrow's timing).

## 3. The clock

T+0:00 is the moment you are gowned and standing at the tool. Write the real clock time next to each row tomorrow.

The pump-down length (assumed 45 min) and turbo spin-down length (assumed 15 min) are guesses. You know these better than this plan does. If your numbers differ, shift the rows; the cut-off rules in the box below do not move.

| T+ | Block | What happens | Minutes |
|---|---|---|---|
| 0:00 | A | Start-up and safety gate | 10 |
| 0:10 | B | OES Capture setup, **before any pump is on** | 12 |
| 0:22 | C | Filmetrics: measure the oxide wafer, 5 points | 13 |
| 0:35 | D | Vent, load, start pump-down | 10 |
| 0:45 | E | Pump-down (assumed 45). Parallel tasks E1 to E6, including logging tests A and B. | 45 |
| 1:30 | F | Final checks, set run time, start recipe, throttle GV1 | 10 |
| 1:40 | G | Etch, up to 30 min | up to 30 |
| 2:10 | H | Purge, turbo stop and spin-down, save data, vent, unload | 25 |
| 2:35 | I | Filmetrics: same 5 points; line flush runs in parallel if allowed | 10 |
| 2:45 | J | Power-down per SOP | 15 |

> **Cut-off rules. These protect the shutdown; the shutdown is never shortened.**
> - Plasma must be OFF by **T+2:10**.
> - Full run of N minutes: plasma must be ON by **T+2:10 minus N**. For N = 28 that is T+1:42.
> - If you miss that: run the **unedited 10-minute recipe** instead, as long as plasma can be ON by **T+2:00**.
> - If you miss T+2:00: **no plasma today.** Finish the no-plasma tests, shut down cleanly, and you have still gained the timing and logging answers.
> - If the mechanical pump has not reached 5e-4 Torr after 60 minutes: no etch. Follow SOP Troubleshooting and tell your supervisor.

## 4. Block A: start-up and safety gate (T+0:00)

Follow SOP "How to turn on the machine". In short:

1. Note the state you find the tool in (powered or not, valve positions). Write it down.
2. Main power switch to "I". PC on. Log in. Start the **FLRIE300-C** program from the desktop; it opens both PLASMICON and OES Capture. Write the power-on time (the manual recommends about 10 minutes of warm-up for the flow controllers and gauges).
3. Chiller on. On the PLASMICON home screen check the Water Flow indicator: at least 2.0 L/min and between 17 and 28 °C.
4. Gases for tomorrow: N2 (vent), CF4, Ar. **No H2.** Open tank valves a quarter turn. Do not touch regulators.
5. Turbo controller: only POWER lit, display reads LEVITATION.

**Go/no-go gate 1.** Stop and get help if any of these is true:
- You are not cleared to work alone and no supervisor is present. **[VERIFY]**
- Water flow or temperature is out of range.
- The turbo controller shows a fault or anything other than LEVITATION.
- A gas you need is not available.

## 5. Block B: OES Capture setup (T+0:10), pumps still off

Why now: if a channel edit upsets PLASMICON's graphing, the fix is to restart the software. The manual says the tool's main power relay depends on its link to PLASMICON (p. 54). **Never close or restart PLASMICON while the turbo is spinning.** Do all channel edits now, while nothing is pumping.

**B1. Identify the spectrometer (1 min).** In OES Capture, read the **Device** field in the status bar at the bottom. Then **Help > About**. Write both down. The SOP says Ocean Optics, but the software manual and the 3,648-pixel files point to ASEQ Instruments (probably the LR1). "ASEQ" or "LR1" in the Device field settles it; nobody needs to be asked.

**B2. Channels (5 min).** **Edit > Channel Log Setup.**
1. Photograph the whole window before touching anything. This is your way back.
2. Check the ten names read exactly `CH1` to `CH10`. **Do not edit any name.**
3. Change only the **Wavelength** column to the values below.
4. Leave **Window** and **Mode** as you find them (last quarter: 3 and Average). Write them down.
5. **Log Interval:** 1 s.
6. **Log File:** click it and give a new name, `OES_2026-12-02_S1.csv`. Note the folder.
7. Before OK, look over this window for any "save spectrum", "log spectrum" or "auto snapshot" checkbox. Write down what you see, even if it is "none". (This is part of Test A. Doing it here means you never reopen this window once a pump is on.)
8. Tick **Enable Logging**. Click **OK**.

| Name | Wavelength to type | What it watches |
|---|---|---|
| CH1 | 750.3 | Argon reference (red) |
| CH2 | 706.6 | Argon, partner for the fluorine lines |
| CH3 | 703.4 | Fluorine |
| CH4 | 685.6 | Fluorine, second line |
| CH5 | 297.5 | CO candidate (oxide product) |
| CH6 | 420.0 | Argon (blue) |
| CH7 | 439.6 | SiF or argon ion, undecided |
| CH8 | 336.9 | Nitrogen (air in the chamber) |
| CH9 | 656.3 | Hydrogen (water) |
| CH10 | 387.4 | CN (nitrogen plus carbon) |

These are the positions this spectrometer reported last quarter, which is why some differ slightly from textbook values. The list is provisional. The reasoning is in `../research/LITERATURE_REVIEW.md` section 5.

**B3. Exposure (2 min).** **Scan Setup** (toolbar). Photograph it first. Look for the same kind of spectrum-saving checkbox here and note the result. Set **Exposure Time = 500 ms** and **Number of Scans = 10**. OK.
- Why 500 ms: at last quarter's 100 ms the fluorine and CO lines were at noise level.
- Why 10 scans: only for the background in the next step.

**B4. Background (3 min).** Click **Analysis** (toolbar) to open the Analysis Options panel. Photograph it.
1. **Subtract Dark Current:** ticked.
2. **Box Car Averaging:** unticked.
3. **Saturation Threshold:** write down the number you find. Do not change it. **[VERIFY]** what it should be; last quarter it was edited mid-run and that clamped a channel.
4. The chamber is dark (no plasma). Click **Start Scan**. When the scan finishes, click **Get Background**. **Subtract Background** ticks itself.
5. Back in **Scan Setup**, set **Number of Scans = 2**. OK. This gives one data point per second. Leave the exposure at 500 ms; changing it throws the background away.
6. Click **Start Scan** and leave it scanning for the rest of the session.

**B5. Check the link (1 min).** Open **Table View**: all ten channels should read near zero (within about ±30). Then in PLASMICON go to **Graphs** (the Graphing Menu) and tap the **OES** display. The traces should be moving.

**Go/no-go gate 2.** If PLASMICON's graph page throws errors or will not open:
1. Put the wavelengths back to the values in your photo.
2. If it still fails, close and reopen the FLRIE300-C program now, while no pump is running, and get the technician.
3. Do not go on to pump-down until the OES graph in PLASMICON works.

Do not open **Graph Page Setup** tomorrow. Pressing OK there clears the history of every graph.

## 6. Block C: Filmetrics before the etch (T+0:22)

1. Take the F20 baseline/reference the way you did last quarter.
2. Measure the **bare silicon wafer once**. Write down what the oxide recipe reports on bare silicon (thickness and goodness of fit). You need this later to recognise "cleared".
3. Pick one oxide wafer. Call it **W1**. Note where the flat is.
4. Measure 5 points with the flat toward you: **C** centre, then **N, E, S, W** each about 30 mm from the centre (S is toward the flat). Write thickness and goodness of fit for each.
5. Save the spectra or screenshot each result if the software allows.

**Go/no-go gate 3.** If the fit is poor at the centre (the software's fitted curve clearly does not follow the measured curve), re-take the baseline and try again. Do not load a wafer you could not measure.

**Now set the run time.** Use the centre thickness d0:

| Centre thickness d0 | "Do process" time | Why |
|---|---|---|
| 120 nm or less | 10 min (recipe unedited) | Already more than enough to clear at 15 nm/min |
| 121 to 320 nm | d0 × 0.093, rounded to a whole minute. Examples: 200 → 19, 250 → 23, 300 → 28, 320 → 30 | 1.4 × the time to clear at 15 nm/min |
| 321 to 375 nm | 30 min (the cap) | Still 1.2 × or more |
| Over 375 nm | 10 min (recipe unedited) | Cannot clear inside the cap; make it a clean rate run and clear it next week |

Write the number on the run sheet. The clock rules in section 3 can still override it.

What the rule does: if the rate really is about 15 nm/min, the wafer clears with margin. If the rate is nearer 7 nm/min, it does not clear, and the leftover oxide gives you an exact rate. Etching 10 minutes past clear costs some silicon on a test wafer and nothing else.

## 7. Block D: load and start pump-down (T+0:35)

Follow SOP "How to load the wafer" line by line. The landmarks:

1. AV2, GV1, AV1 all closed. Chamber lock unscrewed and hanging open. RF cable unscrewed.
2. Gas screen: **Open Vent Valve**. Lift the lid when it frees. **Close the vent valve.**
3. Place W1 centred on the chuck. Note which way the flat points.
4. Close the lid, lock finger tight.
5. **Start MECH1**. Confirm the turbo controller still reads LEVITATION. Open AV1 and AV2 fully.
6. **Write the clock time.** This starts your pump-down timing.

## 8. Block E: pump-down, with parallel tasks (T+0:45)

**The pump comes first.** Stay within sight of the pressure reading. The tasks below fit around these milestones; drop a task rather than miss a milestone.

| Milestone (SOP "How to load the wafer") | Write down |
|---|---|
| Pressure reaches 5e-4 Torr on the mechanical pump | Clock time |
| Close AV1 fully, then open GV1 fully, then press the green start on the turbo controller | Clock time |
| ACCEL goes off, NORMAL comes on | Clock time |
| Open the gauge isolation valve (an alarm appears; the SOP says this is normal) | |
| Pressure reaches 3e-4 Torr or less | Clock time and the lowest reading |
| Close the gauge isolation valve. Screw in the RF cable. | |

**Go/no-go gate 4.** Base pressure must reach the SOP's 3e-4 Torr. Any turbo warning or odd sound: press stop on the turbo controller, close GV1, abort, tell staff (SOP section 2.2).

Parallel tasks. Together they are the two self-run logging tests from `../research/LOGGING_QUESTIONS_RESOLVED.md` (Test A: full-spectrum capture; Test B: process-parameter logging and the OES disk log). No gas, no plasma, and nobody else needs to be asked. Suggested order, about 25 working minutes inside the 45:

| When (after MECH1 start) | Task | Minutes |
|---|---|---|
| Straight away | E3 steps 1 to 4 (start the snapshot test, so its wait runs while you do the rest) | 5 |
| Next | E1 photographs | 5 |
| Next | E2 PLASMICON data log (Test B Part 1) | 6 |
| At least 15 min after the E3 snapshots, 30 if the pump-down allows | E3 steps 5 to 7 | 4 |
| After E3 is finished | E4 menu inventory (Test A) | 4 |
| Only if time and a login allow | E5, then E6 | |

Rule for the whole block: once a pump is on, **Cancel, never OK**, in every OES Capture and PLASMICON dialog. Between E3 step 4 and E3 step 5, open no OES Capture dialogs at all; dialogs are one suspected cause of the log slowdown and would spoil the test.

**E1. Photograph what the tool is really set to (5 min, read-only).** Press Cancel, never OK, on every dialog.
- **Recipe** > Open > `SiO2_etch_10min_12.7nm min`. Photograph every step. You need: each gas setpoint and which MFC it is on; the pressure value the "USER close GV1" step waits for; the pressure setpoint; ICP power; bias power; the "Do process" time; substrate position.
- **Gas > Gas Config:** which gas is on which MFC, full scales, correction factors.
- **Gas > Pressure Control Config** (the gear next to Pressure Control): gain, integral time, derivative time, deadband, and which MFCs are ticked under MFC Selection.
- **Biasing** screen: frequency, duty cycle, and whether pulsing is enabled.

If the recipe is not CF4 25 / Ar 5 sccm, 10 mTorr, 100 W ICP, 20 W bias: stop and ask. Do not "fix" it. **[VERIFY]**

**E2. Find out what PLASMICON logs to disk (6 min, read-only, any login).** This is Test B Part 1. The manual says the data logger starts by itself at start-up and writes a CSV; nobody has ever looked at the file.
1. File Explorer > `C:\Users\Public\Documents\FLRIE300-C\Data\`. Sort by date modified.
2. Press F5 twice, 30 seconds apart. If the newest file grows, the logger is running.
3. Copy the newest file to your USB stick. Open **the copy** in Notepad (never the live file). Photograph the header row. Check the first column is a date and time, and work out the seconds between two neighbouring rows.
4. While you are there, note any files dated Sept 14 or Sept 17 and copy them too.
5. In PLASMICON > **Graphs**, read the Data Log Configuration panel: Start/Stop state, Log Rate, Log File. Write them down.
6. Tap each graph selector (Pressure, RF Power, Gas Flow, OES) and confirm the traces move. Do not open Graph Page Setup.

| What you find | What it means, and what you do |
|---|---|
| Header lists pressure, gas flows, RF forward and reflected, and DC bias | Process logging is solved. Copy the file after the run (checklist item 5). |
| Header lacks some of them | Today's process record is the fallback that is already in this plan: the photo rounds in block G and the graph exports in checklist item 4. Adding the missing columns is E5, or week 2. |
| Folder empty, or newest file not growing | Look at the Data Log Configuration panel. **Only if it shows logging is stopped**, press **Start** once, write down that you did, wait 30 s and recheck with F5. (If it shows logging is running, do not press the button; it would stop it. Check the Log File name and folder instead.) If it is still not growing, carry on with the fallback above. |

Either way the run goes ahead. Nothing here waits on anyone.

**E3. OES disk log and snapshot test (5 min at the start of pump-down, 4 min near the end).** This is Test B Part 3 plus the timing steps of Test A. Last quarter the OES disk log slowed down right after a snapshot was taken, and slowed again later in that run. Find out whether either repeats. The log has been running at 1 s since block B4, so you already have about 25 minutes of undisturbed data.
1. **Baseline, before any snapshot.** Copy the OES log file to USB as `logtest_0a.csv`. Wait 60 seconds by the clock. Copy it again as `logtest_0b.csv`. Open both copies in Notepad and note the last row number of each. The difference is your **baseline rows per minute**. Expect roughly 60, but the software may write a little slower than the 1 s you set (last quarter it wrote every 0.8 s when set faster); whatever you get now is the reference for steps 5 and 6. Then compare two spacings in `logtest_0b.csv`: two neighbouring rows from just after you started continuous scanning (block B4 step 6; skip the first few rows, which come from the slow 10-scan background), and the last two rows. The first column is in days, so seconds = (t2 − t1) × 86,400. The two spacings should match.
2. OES Capture > **Scope View**. Start your phone stopwatch. Click **Take Snapshot**, name it `test1`, OK, then **Save Snapshot** to the USB stick. Stop the stopwatch. Write the clock time and the seconds it took. Do it again as `test2`.
3. Start the stopwatch. Right-click the spectrum > **Export Data to Clipboard**, switch to Notepad, Ctrl+V, Ctrl+S, name it with the time of day (for example `spec_1512.txt`). Stop the stopwatch. Write the clock time and the seconds it took.
4. Leave both snapshots in the list. Do E1 and E2. Touch no OES Capture dialog until step 5.
5. **At least 15 minutes after step 2, and 30 if the pump-down gives you the time** (last quarter's slowdown took 13 minutes to show): copy the log as `logtest_1a.csv`, wait 60 seconds, copy it as `logtest_1b.csv`. Note the last row number of each.
6. Select the test snapshots and **Remove** them. Wait one minute, then repeat the 60-second pair as `logtest_2a.csv` and `logtest_2b.csv`.
7. Write the three row counts on the run sheet.

(Checking the latest minute matters: last quarter the slowdown got worse with time, and an average over the whole file would hide it.)

| Rows added in 60 s: baseline, after snapshots, after Remove | What it means | Snapshot plan for the run |
|---|---|---|
| All three about the same | The disk log is reliable and snapshots are safe | A snapshot in every 5-minute round |
| After snapshots clearly fewer than baseline (less than about three quarters of it) | Snapshots or exports stall the disk log | Only 3 snapshots: 1 minute after plasma-on, mid-run, 1 minute before the end. Save and remove each one straight away. The PLASMICON OES graph export (checklist item 4) and the Trend View export (item 2) become the trend record. |
| Already at baseline, the latest rows are clearly further apart than the rows just after B4 | The disk log degrades by itself | Same 3-snapshot plan. Rely on the Trend View export and the PLASMICON OES graph export. Note it for next week: restart OES Capture before pumps go on. Do not restart anything now. |
| You ran out of time to check | Unknown | Treat as the second row. |

**E4. Is there any continuous full-spectrum capture? (4 min, after E3 step 7.)** This is the rest of Test A. The manual says no; this checks the installed version. You already looked inside Channel Log Setup and Scan Setup in block B, so do not reopen them.
1. Open each menu in OES Capture (**File, Edit, View, Help**) without clicking an item. Write down or photograph anything that is **not** in this list: Print Window, Export Simplified Image, Exit; Scan Setup, Channel Log Setup, Wavelength Calibration, TCP Server Setup; Show Analysis Options, Show Scope / Trend / Table View.
2. In Scope View, right-click the spectrum and photograph the whole menu.
3. Sixth-snapshot test. **Before plasma, do this only if E3 came out clean (all three counts about the same).** Otherwise do it during turbo spin-down, after the OES log has been copied (block H5), so it cannot disturb the run's log. Take six snapshots in a row without removing any (`lim1` to `lim6`). Note what happens at the sixth; the manual says five is the limit. Remove them all.

| What you find | What it means for this quarter |
|---|---|
| Nothing extra (expected) | No continuous full-spectrum capture exists. Full spectra come from timed snapshots, as block G already does, at the pace you measured in E3 steps 2 and 3. If the clipboard export was much faster, use it for extra spectra from next week. |
| An extra item or checkbox that mentions saving or logging spectra | Photograph it and leave it off today. Try it next week during pump-down for 2 minutes and see whether a file grows. |

**E5. Optional: add the missing PLASMICON log columns (Test B Part 2).** Only if all of these are true: E2 showed columns missing; you have an Administrator-level login you are allowed to use (this is a question of access, not of know-how; the steps are in `../research/LOGGING_QUESTIONS_RESOLVED.md`, Question B, steps 5 to 7); E1 to E4 are done; and at least 10 minutes of pump-down remain. Otherwise it moves to week 2 and today's photos and graph exports stand in. Never open Graph Page Setup.

**E6. If time still remains:** measure the second oxide wafer on the Filmetrics, only if you can still see the tool or a partner is watching it.

## 9. Block F: start the run (about T+1:30)

1. **Clock check.** Apply the cut-off rules in section 3. Decide: full run of N minutes, 10-minute run, or no plasma.
2. **OES check.** Still scanning, Enable Logging ticked, the log file growing, Table View near zero.
3. PLASMICON > **Recipe** > Open > `SiO2_etch_10min_12.7nm min`.
4. **Only if you are doing the full run:** edit the time in the wait step labelled "Do process" to N minutes. This is the one recipe edit the SOP allows. **[VERIFY]** whether the professor wants a "Save As" copy under a new name or an edit in place. If you edit in place, set it back to 10:00 afterwards.
5. **Alarms** > **ACK ALL ALARMS**.
6. Press **Run** (top right). Go to the **Gas** screen.
7. At step "USER close GV1": close GV1 **slowly**. Pressure starts to rise at roughly 80% closed. Keep going gently until the process pressure reaches 1e-2 Torr or pressure control switches on. **Then take your hand off GV1 for the rest of the run.** Note how far you turned it (count turns from fully open, or photograph the handle).
8. **Plasma on:** write the PC clock time to the second. CH1 in OES Capture will jump.

The PID will stay on, as the recipe has it. Your job tomorrow is to record what it does, not to change it.

## 10. Block G: during the etch

**At about 30 seconds: exposure check.** Look at CH1 and CH6 in Table View and at the saturation LED (leftmost in the status bar).

| You see | Do |
|---|---|
| CH1 and CH6 both below three quarters of the Saturation Threshold, LED green | Nothing. Expected: a few thousand counts. |
| LED red, or CH1 or CH6 above three quarters of the threshold | Within the first 2 minutes only: Scan Setup, Exposure 100 ms, Scans 10. Write the time. The background is lost; that is acceptable. |
| CH1 below about 1,000 | Nothing. Note it. |

After minute 2, change **nothing** in OES Capture: not exposure, not threshold, not channels.

**At 1 minute, then every 5 minutes: one round.** A round takes about a minute.

1. Snapshot (if section E3 allows): Scope View > Take Snapshot > name `S1_t01`, `S1_t05`, `S1_t10` and so on.
2. Phone photo of the **Gas** screen (flow readings, pressure reading, pressure setpoint).
3. Phone photo of the **ICP** screen (forward, reflected).
4. Phone photo of the **Biasing** screen (forward, reflected, DC Bias).
5. Glance: recipe step, stack light green, chiller flow.

In the 1-minute round also write on the run sheet: CF4 flow reading, Ar flow reading, pressure, and the CH1, CH8 and CH9 values. CH8/CH1 and CH9/CH1 are your chamber-state numbers for this run.

Between rounds, save snapshots four at a time (Save Snapshot, then Remove). At most five can wait in the list.

**Take the last snapshot 1 minute before the timer ends.**

**What to watch for (for your notes, never for stopping):**
- Slow waves in CH1 and CH6 over many minutes. If CH6 (blue) cycles about twice as fast as CH1 (red), those are thickness fringes. One full CH6 cycle is about 143 nm of oxide removed; one CH1 cycle is about 258 nm.
- A moment when the waves stop and the traces go flat. Write the time. That may be the clear.
- Any sudden jump in all channels at once. Write the time and anything that happened in the room.

Do not expect a sharp step. Last quarter the centre etched about 15% faster than the edge, so a clear would smear over a few minutes.

**The run always goes to its set time.** You do not stop early because the OES looks finished.

### Abort criteria

Stop the recipe if:
- ICP reflected power stays above 15 W (SOP section 2.2).
- A water flow or temperature alarm appears (the interlock will cut RF anyway).
- The plasma goes out: CH1 falls to near zero and stays there.
- The process pressure will not hold near 1e-2 Torr.
- Any turbo warning or abnormal sound: also press stop on the turbo controller and close GV1 (SOP section 2.2).
- Any alarm you do not understand.

How to stop (SOP "If you need to manually stop the recipe"): Recipe menu > red stop > stop. Gas menu > Pressure Control off > set flows to 0 > wait for 0 > close the MFC valves. Then tell your supervisor. Write the time. An aborted run still gives a rate if you know the plasma-on and plasma-off times.

## 11. Blocks H, I, J: after the run

**H1. Plasma off:** write the PC clock time.

**H2. Safe state (SOP "General Operating Instructions", Post Process):** RF at 0 W, flows at 0.0 sccm, gas valves closed, PID disabled.

**H3. Argon purge:** do it exactly as you were trained. 3 minutes; 5 minutes if the tool is being powered down for the day. **[VERIFY]** the valve positions; the SOP wording does not give them.

**H4. Turbo stop and unload (SOP "How to unload the wafer").** Read section 11A question 1 first. Until the professor says otherwise, follow the stricter Section 2.2 rules: AV2 stays open and MECH1 stays on until the turbo has fully stopped, and you do not vent until it has. Write the time you press stop and the time it has stopped.

**H5. While the turbo spins down, save data.** Do it now, before any buffer wraps.

### Data-saving checklist

| # | What | How | Done |
|---|---|---|---|
| 1 | OES disk log | Copy `OES_2026-12-02_S1.csv` to USB | |
| 2 | OES Trend View | Right-click the trend graph > Export Data to Clipboard (or to Excel) > paste into Notepad > save `S1_OES_trend.txt`. Do this within 60 minutes of plasma-on. | |
| 3 | Snapshots | Save Snapshot for each one; copy the files | |
| 4 | PLASMICON graphs | Graphs page. For each of Pressure, RF Power, Gas Flow, OES: right-click (tap and hold) > Export Data to Clipboard > Notepad > save `S1_PLASMICON_pressure.txt` and so on | |
| 5 | PLASMICON data log | Copy the newest file from `C:\Users\Public\Documents\FLRIE300-C\Data\`. Copy it; do not open the live file. | |
| 6 | Photos | Recipe steps, Gas Config, Pressure Control Config, Channel Log Setup (before and after), Scan Setup, Analysis panel, all the 5-minute rounds | |
| 7 | Filmetrics | Before and after values, saved spectra or screenshots | |
| 8 | Run sheet | Photograph the paper | |

About the "30-minute buffer": there is no 30-minute limit. The on-screen Trend View holds the last 3,600 points. At one point per second that is 60 minutes, so nothing is lost in a 30-minute run if you export soon after. The disk log (item 1) is continuous and has no such limit; it appends, which is why it got a new file name today. The PLASMICON OES graph held one hour last quarter; the other graphs' lengths are unknown, which is why item 4 happens right away.

**I. Filmetrics after the etch.** Look at the wafer first: oxide is coloured, bare silicon is plain grey. Then measure the same five points in the same orientation.

"Verified clear" means all of these:
1. The wafer shows no oxide colour anywhere.
2. At all five points the F20 reports what it reported on the bare silicon wafer in block C (near-zero thickness or a failed fit).
3. You wrote down the F20's lower limit for oxide. A standard F20 cannot see oxide much thinner than about 15 nm [from memory; check the instrument's spec]. **[VERIFY]** So "cleared" means "below what the F20 can see".

If the centre has cleared and the edge has not, record it as a partial clear. It is neither a clean rate nor a clean clear, but the edge points still give a rate.

**Rate.** For each point with oxide left: rate = (before − after) ÷ plasma minutes. Use plasma-on to plasma-off from your written times, not the recipe timer. Example: 300 nm before, 140 nm after, 20.0 minutes gives 8.0 nm/min. If the wafer cleared, you only know the rate was at least d0 ÷ plasma minutes; the OES traces may give the clear time later.

**J. Power-down:** SOP "How to power down", including the argon flush of the CF4 line. If allowed, do the post-etch Filmetrics while the flush runs.

### 11A. Questions for the professor or technician

Not on this list, on purpose: continuous full-spectrum capture and process-parameter logging. Staff have already said they do not know. Blocks B and E answer both from the software itself, and the fallbacks (timed snapshots, graph exports, photo rounds) are already part of the run.

Before or at the start of the session:

1. **Shutdown order.** SOP section 2.2 says never close AV2 while the turbo is on or spinning down. "How to unload the wafer" says close AV1, AV2 and GV1 and then stop the turbo. Which is right?
2. **Am I cleared to run alone, and may I edit the "Do process" time?** Save As a copy, or edit in place?
3. **Post-etch argon purge:** which valves are open, and through which MFC does the 50 sccm flow?
4. **May I use an Administrator-level login in PLASMICON** to view, and later add channels to, Data Log Config? This asks for access only; you do not need anyone to show you how (the manual covers it, sections 7.2, 7.3 and 7.9). If the answer is no or "not sure", nothing is blocked: photos and graph exports are the process record.
5. **May I change the OES exposure to 500 ms and re-point the ten channels** (names untouched)?

Later, not for tomorrow:

6. The SOP waits for 5e-4 Torr on the mechanical pump; the manual allows turbo start below 1 mTorr and warns about long roughing with no gas flow. Is 5e-4 deliberate?
7. Lab 3's spectrum was dominated by nitrogen. Can someone check the H2 line and the chamber for leaks before H2 is used again?
8. Is PRES1 a Pirani gauge (manual) or an ion gauge (SOP)?
9. What is the bias duty cycle, and is 20 W the peak or the average?
10. What caused the turbo failure, and did any SOP step contribute?

## 12. Quick card (print this page)

**SESSION 1, 2026-12-02. One oxide wafer. Baseline recipe. Fixed time. No H2. No auto-stop. PID as the recipe has it.**

**Clock cut-offs (T+0:00 = at the tool):**
- Plasma OFF by T+2:10.
- Full N-minute run: plasma ON by T+2:10 − N.
- Else 10-minute unedited recipe if plasma ON by T+2:00.
- Else no plasma. Never shorten the shutdown.

**Order:** A start-up → B OES setup (pumps off) → C Filmetrics 5 points → D load → E pump-down + photos + logging tests → F start → G etch → H purge, spin-down, save → I Filmetrics → J power-down.

**OES Capture (do before any pump is on):**
- Photograph Channel Log Setup first. Names stay `CH1`..`CH10`. Change wavelengths only.
- CH1 750.3 | CH2 706.6 | CH3 703.4 | CH4 685.6 | CH5 297.5 | CH6 420.0 | CH7 439.6 | CH8 336.9 | CH9 656.3 | CH10 387.4
- Log Interval 1 s. New Log File `OES_2026-12-02_S1.csv`. Enable Logging ticked.
- Exposure 500 ms. Scans 10 → Start Scan → Get Background → Scans 2 → Start Scan.
- Dark current ON. Box car OFF. Write down the Saturation Threshold; do not change it.
- Check PLASMICON > Graphs > OES is alive. Never restart software with the turbo spinning.

**Run time from centre thickness d0:** ≤120 nm → 10 min | 121 to 320 → d0 × 0.093 (300 → 28) | 321 to 375 → 30 | >375 → 10 min.

**Pump-down: write four times.** MECH1 start | 5e-4 reached | turbo NORMAL | base pressure (value too).

**During pump-down (Cancel, never OK, in every dialog):**
- First, E3 start: copy the OES log twice 60 s apart; the rows added are the baseline (roughly 60). Then 2 timed snapshots (leave them in the list) and 1 timed clipboard export. Write the clock times.
- E1: photos of recipe steps, Gas Config, Pressure Control Config, Biasing.
- E2: data folder `C:\Users\Public\Documents\FLRIE300-C\Data\`. Newest file growing? Copy it, photograph the header: pressure, flows, RF, DC bias there? Graphs page: Start/Stop state, Log Rate, Log File. Not growing → press Start, note it.
- E3 end, 15 to 30 min after the snapshots: copy the log twice 60 s apart. Remove the snapshots, wait 1 min, copy twice again. Clearly fewer rows than the baseline (under three quarters) → only 3 snapshots in the run.
- E4: OES Capture menus and right-click menu: anything that saves spectra by itself? Sixth-snapshot test only if E3 was clean; otherwise at spin-down.
- E2 Start button: only if the panel shows logging stopped.
- Missing log columns or no Administrator login → photos and graph exports are the record. Ask nobody; carry on.

**At GV1:** slow. Stop at 1e-2 Torr or when pressure control comes on. Then hands off.

**Plasma on: write the time.**
- 30 s: CH1 and CH6 under three quarters of the threshold? LED green? If not, 100 ms / 10 scans, within 2 minutes only.
- 1 min, then every 5 min: snapshot, photo Gas, photo ICP, photo Bias, glance.
- 1-min round: write CF4 flow, Ar flow, pressure, CH1, CH8, CH9.
- Last snapshot 1 min before the end.
- After minute 2 touch nothing in OES Capture. Never touch GV1 or Graph Page Setup.

**Abort:** ICP reflected over 15 W | water alarm | plasma out | pressure not holding | any turbo warning or noise | any alarm you do not understand. Recipe > red stop > stop; Gas: Pressure Control off, flows 0, wait, close MFC valves.

**Plasma off: write the time.**

**Save before leaving:** OES disk log | OES trend export (within 60 min of plasma-on) | snapshots | PLASMICON graph exports ×4 | PLASMICON data-log file | photos | Filmetrics before and after | run sheet.

**After:** look at the wafer colour. Filmetrics, same 5 points. Rate = (before − after) ÷ plasma minutes.

## 13. Run sheet (print and fill in)

| Item | Value |
|---|---|
| Date / operator / supervisor present? | |
| T+0:00 clock time | |
| Tool power-on time | |
| Chiller flow (L/min) / temperature (°C) | |
| OES Device field / software version | |
| Channel Window / Mode as found | |
| Saturation Threshold as found | |
| Exposure (ms) / scans | |
| Wafer ID / flat direction on chuck | |
| Bare Si reading on F20 (nm / fit) | |
| Before: C / N / E / S / W (nm) | |
| Fit quality before: C / N / E / S / W | |
| "Do process" time chosen (min) | |
| MECH1 start time | |
| 5e-4 Torr reached at | |
| Turbo start / NORMAL at | |
| Base pressure (Torr) at time | |
| Recipe name as run | |
| Recipe setpoints from photos: CF4 / Ar / pressure / ICP / bias | |
| GV1 hand-off pressure in recipe / PID setpoint | |
| MFCs ticked in MFC Selection | |
| Bias frequency / duty / pulsing on? | |
| GV1 position at hand-off (turns) | |
| **Plasma ON (hh:mm:ss)** | |
| At 1 min: CF4 flow / Ar flow / pressure | |
| At 1 min: CH1 / CH6 / CH8 / CH9 | |
| ICP forward / reflected (W) | |
| Bias forward / reflected (W) / DC bias (V) | |
| Exposure changed? Time and new values | |
| Events (time, what) | |
| Waves seen? Went flat at (time) | |
| **Plasma OFF (hh:mm:ss)** | |
| Purge start / end | |
| Turbo stop pressed / fully stopped | |
| After: C / N / E / S / W (nm) | |
| Fit quality after: C / N / E / S / W | |
| Wafer colour after | |
| Rate at each point (nm/min) | |
| Outcome: cleared / partial / not cleared | |
| Spectrum-saving checkbox in Channel Log Setup / Scan Setup? | |
| Snapshot test: clock times of test1 / test2 / clipboard export | |
| Seconds per snapshot / per clipboard export | |
| Rows added in 60 s: baseline / after snapshots / after Remove | |
| OES Capture menu or right-click items not in the manual | |
| What happened at the sixth snapshot | |
| PLASMICON data log found? Growing? Row spacing (s) | |
| Data log header columns (pressure / flows / RF fwd, refl / DC bias / CH1..CH10) | |
| Data Log panel: Start/Stop state / Log Rate / Log File | |
| First run of the day? Hours since last vent / last plasma | |

## 14. After the session

1. Copy everything into `2026_Winter_Directed_Study/data/2026-12-02_S1/`.
2. Write half a page in `2026_Winter_Directed_Study/lab_sessions/2026-12-02.md`: what happened, the times, the rate, anything odd.
3. Bring the files to the next analysis session. The first things to compute are in `../research/QUARTER_ROADMAP.md`, week 1.
