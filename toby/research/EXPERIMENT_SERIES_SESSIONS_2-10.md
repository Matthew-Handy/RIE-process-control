> **Historical planning document.** For Sessions 3-10 use the [15 Dec audit and eight-session plan](../analysis/2026-12-15_audit/AUDIT.md) and [Session 3 plan](../lab_sessions/SESSION_3_PLAN.md). The proposed durations, second run, stop shortcuts, use of pressure SV as memory and automatic endpoint gates below are superseded. This document is not an operating procedure.

# Experiment series, Sessions 2 to 10: towards an automated OES endpoint

Written 2026-12-02 after Session 1, the audit (`../analysis/2026-12-02_session1/C_AUDIT_AND_NEXT_STEPS.md`) and the student's answers to the professor questions. Tasks C and D of the planning brief. Recipe B1 and the confound ranking are in `PID_AND_CONFOUND_CONTROL.md`. This file updates `QUARTER_ROADMAP.md` (sections 3 to 5) and the Session 2 plan in `../lab_sessions/2026-12-02.md` section 13; where they disagree, this file is newer.

**SOP safety rules override everything here.** Tags: [DOCUMENTED] manual or SOP; [MEASURED] Session 1 data; [INFERRED] my deduction; [UNVERIFIED] check on the tool; [recall] from memory, not looked up.

---

## One-screen summary

**Success (student's definition):** a working *automated* endpoint, ideally also for PR on oxide. A fast etch rate alone is not enough.

**The path, in four gates:**

1. **Session 2: is the Session 1 event the oxide clear?** A 2:00 etch on a fresh oxide wafer with recipe B1 (fixed flow, no bias-only phase). Removed thickness decides: **78 nm or more removed = fast (39+ nm/min): the event was the clear. 50 to 78 nm = middle. Under 44 nm = the event was not the clear (44 to 50 nm: too close to call).** In the same session, no-risk dry tests of PLASMICON's Wait For (no gas, no RF).
2. **Sessions 3 and 4: does the event belong to the wafer?** Session 3 re-uses the Session 2 wafer: with about 60 nm left, a wafer event must come at (thickness left ÷ rate), about 1.5 min, **not** at about 3.2 min again. A second plasma run on the now-bare wafer in the same pump-down is the bare-silicon control and the first seasoning data point. Session 4 is a full-thickness repeat with the detection rule run in "shadow mode" (computed afterwards, not connected to the recipe).
3. **Session 5: manual-trigger recipe with a built-in time cap (Level B), with the automatic rule in shadow.** Arming the automatic stop already in Session 5 is the professor's call (it needs Session 1, scored offline, to count as the third through-clear). Otherwise the **first attended automatic stop is Session 6**, if the dry tests show that the recipe engine can see the OES channels.
4. **Sessions 7 to 9: PR on oxide.** Blanket PR first (rate and OES signature), then a patterned wafer with a large open area. Expect a weaker signal; Level C (timed) is the honest fallback.

**Time:** one pump-down per 3-hour session. A second plasma run **on the same wafer** fits (about +11 min); a second **wafer** needs a second pump-down (about +80 min plus turbo spin-down, which has never been timed) and does not fit in 3 hours.

**Wafers:** about 5 oxide wafers left. The plan uses all 5 by Session 8. Re-using the Session 2 wafer in Session 3 saves one. If no more wafers can be had, Session 6 is dropped first.

**Top questions (section D):** professor OK for turbo start at about 1 mTorr (SOP says 0.5); professor sight of recipe B1; whether the recipe engine can read custom-named OES channels (dry test D1, Session 2); 2 or 3 more oxide wafers; whether O2 is plumbed.

---

## C1. Timeline of a session, and how many runs fit

Pump-down numbers [MEASURED 2026-12-02]: MECH1 start to about 1 mTorr 27.8 min; turbo start to 3e-4 Torr 10.5 min; turbo start to 1e-4 Torr 29 min. The 72.6 min "to gas-on" included idle time and is not a pump-down time (student, answer 6). Turbo spin-down: **never timed** (shown as X below; time it in Session 2).

Turbo start: the student now starts the turbo at about 1 mTorr. **SOP Rev 5 section 2.2 says "Never turn on turbo pump if pressure is above 0.5 mTorr"**; the manual says "below 1 mTorr" (p. 55); 0.5 mTorr is the display floor of the process gauge. Until the professor approves it in writing, follow the SOP (in Session 1 the reading touched the floor about 4 min after first reaching 1 mTorr, so the cost is about 4 min).

| Clock | Activity | Minutes |
|---|---|---|
| 0:00 | Chiller on (manual: 5 min before process; gauges and MFCs need 10 to 15 min warm-up). ACK alarms. Manifold CH1 = Ar, CH4 = CF4, photo. Data log running? OES Capture started. | 15 |
| 0:15 | F20: fresh baseline, re-seat test (session 2 only), nine-point map of the wafer to be etched | 15 |
| 0:30 | Load wafer (flat towards the door), close lid, **MECH1 start = T0** | 3 |
| T0 + 28 (about 1:00) | 1 mTorr: close AV1, open GV1 fully, turbo start (or wait for the SOP's 5e-4 reading, about +4 min) | |
| T0 + 32 | Turbo NORMAL, gauge isolation valve open | |
| During pump-down | Dry tests (C4), photos, F20 work on other wafers, recipe check | (free) |
| T0 + 58 (about 1:30) | 1e-4 Torr. **Leak-up test (5 min), scheduled, see Session 2 item 8.** Gauge valve **closed**. | 5 |
| 1:35 | Run recipe B1: gas + 2 min GV1 hold + plasma (2 to 6 min) + shutdown steps | 5 to 9 |
| (optional) | **Second run, same wafer:** wait 3 min, Run again; GV1 stays where it is | +11 |
| about 1:45 | Ar chamber purge 3 min + CF4-line purge 3 min (SOP) | 8 |
| about 1:53 | Turbo STOP; wait for full stop with AV2 open and MECH1 on (SOP 2.2). Copy data files meanwhile. | **X (unknown; guess 10 to 20)** |
| 1:53 + X | Close AV2, vent, unload | 8 |
| about 2:15 to 2:25 | F20 after-map, fresh baseline within 15 min, bare-Si reference | 15 |
| about 2:30 to 2:40 | Notes, photos filed | 10 |

**Result:** one run ends at about 2:30 to 2:40 (20 to 30 min spare). Two runs on the same wafer end at about 2:45. Three runs are possible only if X is short.

**A second wafer (second pump-down):** vent and load 8 + rough 28 + turbo to 1e-4 29 + run 9 + purge 8 + spin-down X = **about 82 min + X** (about 95 to 100 min). It needs a 4.5-hour session or two sessions. Gas-on at 3e-4 instead of 1e-4 would save about 18 min per pump-down but changes the chamber dryness between runs, so it is not used for comparisons. Venting with the turbo spinning behind a closed GV1 would need AV1 roughing while the turbo runs, which SOP Rev 5 forbids ("AV1 must be fully closed when turbo is running").

**Why same-wafer second runs are still worth it:** after a through-clear the wafer is bare silicon, so a second run is a free **bare-silicon control** and a **seasoning** data point (same wafer, chamber once-used, no vent). It costs no wafer and about 11 minutes.

---

## C2. Statistics: what one run can and cannot show

**F20 repeatability has never been measured.** The 145 to 152 nm spread on the Session 1 wafer is *within-wafer* thickness variation, not instrument noise. Session 2 measures it: lift and re-seat the wafer three times at the centre and at one edge point, before etching. Call the resulting standard deviation σ_F.

**Rate from one interrupted run.** Removed thickness at a point = before − after. Its uncertainty is about √2·σ_F plus a placement term (thickness gradient times placement error; the Session 1 wafer changed by up to 7 nm over 40 mm, so 2 mm of mis-placement adds well under 1 nm [INFERRED]). Averaging the five plan points divides the measurement part by about √5. Datasheet accuracy for thick oxide is "the greater of 0.4 % or 1 nm" (lit update 3.8), so σ_F of about 1 nm is the expectation [UNVERIFIED until measured]. Then a 2-minute run removing 50 to 90 nm gives the rate to about 2 to 3 %, and the timing (ICP on to RF off, from the 0.5 s OES record) adds under 1 %. **Metrology is not the limit. Run-to-run process variation (call it σ_run) is, and it is unknown.** One thesis on a similar small ICP found CF4 at low bias and low pressure not repeatable (lit update 3.5).

**Comparing two conditions** (two-sided 5 %, 80 % power, t-test approximation): the smallest difference reliably detected, in multiples of σ_run:

| Runs per condition | Detectable difference |
|---|---|
| 1 | not testable (no estimate of σ_run) |
| 2 | about 5.4 σ_run |
| 3 | about 3.0 σ_run |
| 4 | about 2.4 σ_run |

With 9 sessions there is no room for 3-versus-3 comparisons of recipe settings. So the plan **avoids between-condition comparisons** and uses designs where each run tests a prediction made before it:

- **Prediction test (most runs):** the endpoint event must appear inside the window (thinnest point ÷ rate, thickest point ÷ rate), widened by 15 %. A run inside the window is a pass; outside is a fail. With three passes (Sessions 3, 4, 5) at different starting thicknesses, the chance that a chamber transient at a fixed time fits all three is small [INFERRED].
- **Repeatability estimate:** Sessions 2 to 6 give 4 to 5 rate values (from metrology or from event time). Their spread is the first estimate of σ_run. Write it into Rev 6 with the number of runs.

**The OES event itself is far above noise:** a 20 % step against about 0.3 % scatter in 30 s windows (analysis B `ratio_metrics.csv`). The difficulty is drift (up to 20 % over 10 min in F/Ar), not noise. Rules must be built against drift (C5).

---

## C3. Session-by-session plan

Wafer codes: **W1** = Session 1 wafer (probably bare or nearly bare). **W2 to W6** = the five remaining oxide wafers (about 149 nm, 100 mm). **Si** = bare silicon wafers. **PR-Si** and **PR-W6** = resist wafers made by the student.

### Ledger

| Session | Wafers used | Main question | Dry/side tests |
|---|---|---|---|
| 2 | W2 (2:00 partial); W1 and Si measured only | Is the Session 1 event the clear (rate)? | D1 to D4 dry tests; spin-down timed; F20 re-seat |
| 3 | W2 again (through clear) + run 2 on bare W2 | Does the event follow the wafer? Bare-Si control. Seasoning point. | Snapshot test if not done |
| 4 | W3 (full, through clear, shadow rule) + optional run 2 | Repeat at full thickness; rule fixed in advance | D5 self-reference test |
| **Gate 1** | | Signal real and repeatable? Engine usable? | |
| 5 | W4 (manual-trigger recipe, rule in shadow; auto-stop armed only if the professor accepts Session 1 as the third through-clear) | Third validation run; Level B procedure | |
| 6 | W5 (two ignitions: timed 60 s, then auto-stop) | First (or second) attended automatic stop, at an unknown thickness | **dropped first** if wafers run out *and* Session 5 already armed the auto-stop |
| (week 6, outside sessions) | Coat PR-Si and PR-W6 | | |
| 7 | PR-Si (blanket resist) + optional O2 ash run | Resist rate and resist OES signature | |
| 8 | PR-W6 (patterned) through clear + optional O2 strip | Does the oxide clear show through the resist? | |
| **Gate 2** | | Level A, B or C for PR on oxide | |
| 9 | W7 if available, else W5 freed by dropping Session 6 | PR-on-oxide with endpoint (or the best remaining run) | Independent user follows Rev 6 |
| 10 | Buffer; other uses; hand-over | | |

### Session 2: the interrupted etch, with the confound controls

- **Objective.** Measure the ICP-phase etch rate with no bias-only phase, to decide whether the Session 1 event (188 to 226 s after ICP on) was the oxide clear. Run the no-risk dry tests of the recipe engine. Measure F20 repeatability and turbo spin-down.
- **Wafers.** W2 etched. W1 and a bare Si wafer measured only (W1 then stays available as a bare-Si control).
- **Recipe.** B1 (`PID_AND_CONFOUND_CONTROL.md` section B3): bias off during a 2-minute timed GV1 hold, gas-only target **8.0 mTorr** (match Session 1's plasma pressure), bias on less than 1 s before ICP, PID off, step 15 = **2:00**. Professor must have seen B1 (and approved the 1 mTorr turbo start, or follow the SOP's 0.5).
- **Before pump-down.** Manifold set and photographed. Data log running. F20: fresh baseline; **re-seat test** (centre and one edge point, three times each) on W2; nine-point map of W2 (five plan points + four points 5 to 10 mm from the edge; sketch positions; flat towards you). Photograph Scan Setup (change nothing), the fibre entry, the holder.
- **During pump-down** (about 57 min; the software is slow, so do these **in this order and drop from the bottom** when time runs short; **exception: item 8, the leak-up test, is never dropped. Do it second, right after D3, once the pressure is near 1e-4 Torr, and drop something else instead**):
  1. **D3 (step skip and Pause on a plain Duration step) — required before the plasma run**, because it is the abort for B1.
  2. Photograph Pressure Control Config (companion file A3). 5 min.
  3. D1 (read-only tag list). 5 min.
  4. D2 and D4 (always-true / never-true, persistence, dead link), only if D1 shows OES tags. 15 min.
  5. Bare-Si reference on the F20 (needed anyway after the run; doing it now saves time later). 5 min.
  6. Snapshot test (rows per minute before and after test snapshots, in the dark). 10 min.
  7. Nine-point map of W1 (can move to Session 3). 10 min.
  8. **Leak-up (rate-of-rise) test: NOW SCHEDULED FOR SESSION 2 (student request 2026-12-02; do not move it).** It is cheap (about 5 min) and answers where the nitrogen in the OES comes from (real leak vs residual air/wall outgassing; see `OES_LINE_IDENTIFICATION_AND_CANDIDATES.md`). Do it right after the turbo has reached about 1e-4 Torr and before gas-on, **with all flows 0**. Procedure [UNVERIFIED: the manual has no leak-test procedure; the steps below use only valve actions the SOP already uses, but ask the professor to OK it first]:
     **Valve and pump states for the whole test (all from SOP Rev 5 section 2 and manual p. on pumping; the only valve you move is GV1):**
     | Part | State during the test | Why |
     |---|---|---|
     | **MECH1** (mechanical pump) | **ON, do not touch** | It is the turbo's backing pump. The turbo must never run without it (SOP: MECH1 stays on until the turbo has fully stopped). |
     | **AV2** (turbo backing valve) | **OPEN, do not touch** | SOP: "Never close AV2 if the turbo pump is on or spinning down"; the turbo's exhaust goes through it to MECH1. Closing it is the one mistake that could hurt the turbo. |
     | **AV1** (roughing bypass) | **CLOSED, do not touch** | SOP: "Never turn on turbo pump if AV1 is open"; manual: do not leave AV1 open while pumping with the turbo (it can damage it). Opening AV1 here would also connect the chamber straight to MECH1 and let backstreaming oil and a pressure burst reach the chamber. The test does not use it. |
     | **GV1** (gate valve, chamber to turbo) | **Closed by you for 5 min, then re-opened** | The SOP already closes and throttles GV1 with the turbo running (that is how the process pressure is set), so closing it is a normal action. With GV1 shut and no gas flowing, the turbo spins freely against almost no load, so it is not stressed. |
     | **Vent valve** | **CLOSED, do not touch** | SOP/manual: never open it while the turbo is on and GV1 is open. |
     | Gas flows | All 0 | Any flow would add pressure that is not a leak and mask the result. |
     **Turbo and pump safety checks before closing GV1:** the turbo controller reads normal running (no warning, no red PRF, no unusual noise); the turbo has been running at least ~15 min (past the spin-up); pressure is at or below about 1e-4 Torr (so very little gas is ever trapped); MECH1 sound normal. Do not start the test during spin-up or spin-down. If any warning or noise appears at any point, follow the SOP abnormal-startup rule: press STOP on the turbo controller, close GV1 (already closed in this test), abort, notify staff. In that case still keep AV2 open and MECH1 on until the turbo has fully stopped (SOP section 2.2).
     1. Photograph the home screen (PRES2, valves, turbo state). Note PC-clock time and PRES2 reading. The process gauge must be in the same state it was when you read 3e-4 and 1e-4 Torr during the Session 1 pump-down (that is how you got those numbers); do not open or close the gauge isolation valve for this test unless the SOP step you are on says so. Make sure OES Capture is scanning with the data log running.
     2. Close GV1 **slowly and fully** (it is a manual valve; do not force it at the end of travel). Start a timer. Do not touch anything else.
     3. **[Correction 2026-12-08: read PRES1, the low-pressure gauge behind the gauge isolation valve, which must be open; PRES2 floors at 5e-4 Torr and cannot show this rise. Wherever this test says PRES2, use PRES1, including the 1e-3 Torr abort.]** Write PRES2 every 30 s for 5 min (or photograph the Graphs page, which logs it). Also watch the 336.9 nm channel level (no plasma, so it will be about zero; it is only to confirm scanning).
     4. Re-open GV1 **slowly (about 10 s, fully open) while watching the turbo controller**; the SOP pumping sequence ends with GV1 fully open, so that is the normal state. Because the pressure is still low, the gas that reaches the turbo is a trivial amount. Confirm PRES2 falls back toward 1e-4 Torr and the turbo controller still reads normal before doing anything else (no gas-on, no recipe) for another 5 min.
     5. Rate of rise = (P_end - P_start) / minutes, in Torr/min. Record chamber volume if known. **Reading it:** a straight line that keeps climbing = real leak (or steady outgassing); a rise that curves over and flattens within a couple of minutes = water/wall outgassing, not a leak. Repeat at the same point in Session 3 and after a long pump (e.g. 1e-5 Torr if reached) to see if it falls with pump time.
     6. Optional second look (free): in the first 30 s of plasma on Session 2, the 336.9 nm level vs. the Session 1 run (strong then decaying) says whether the nitrogen emitter is the same size after a different pump-down.
     **Abort rule:** re-open GV1 (slowly) as soon as PRES2 reaches **1e-3 Torr** (10x higher than the start), or earlier if the turbo controller shows any warning or you hear anything unusual. The low limit is deliberate: the gauge type is not known [UNVERIFIED], and a hot-filament ion gauge should not sit at high pressure. A real leak or outgassing in 5 min should stay well below this; if it hits 1e-3 Torr that is itself a result (a big leak) and you stop the test there.
     **What never to do in this test:** close AV2, open AV1, stop MECH1, open the vent valve, or start a recipe with GV1 closed.
  B1 and B1a must already be built **before** pump-down (they are recipe edits; do them while the chiller warms up).
- **The run.** Run B1. At step 8 close GV1 to about 8.0 mTorr. About 15 s before the hold ends, check PRES2 is 7 to 9 mTorr; if not, type 16 and restart (gas only so far, wafer untouched; companion file B3). Write: PRES2 at the end of step 8; first light; ICP on; RF off (PC clock); PRES2, flows and **DC bias photo** at +30 s and +90 s. One Scope View photo at about +60 s. In the first minute check 703.4 and 685.3 nm are well above zero.
- **After.** Purge, time the turbo spin-down (STOP pressed to controller back at LEVITATION), vent, nine-point map of W2 with a fresh baseline taken within 15 min, bare-Si reference again.
- **Decision rule.** Use the mean of the five plan points of W2: removed Δ = before − after; rate R = Δ ÷ ICP seconds × 60. Session 1 implication: the fraction f of the ICP-phase rate at which Session 1's 166 s bias-only phase must have etched for the event to be the clear is f = (148.6 nm ÷ R[nm/s] − 207 s) ÷ 166 s (207 s = mid-event).

| Removed in 120 s (Δ) | Rate R | f | Meaning | Next |
|---|---|---|---|---|
| over 100 nm | over 50 nm/min | below 0 | Faster than the event implies. Check times and map before believing. | Repeat the 2:00 run (W3) |
| 78 to 100 nm | 39 to 50 | about 0 | **Fast.** The Session 1 event fits the clear, and the bias-only phase etched little. | Session 3 as planned |
| 50 to 78 nm | 25 to 39 | 0 to 1 | **Middle.** The event can be the clear only if the bias-only phase etched at a good part of the ICP rate. Still a clean rate. | Session 3 as planned (it decides) |
| 44 to 50 nm | 22 to 25 | about 1 | Too close to call | Session 3 as planned |
| under 44 nm | under 22 | over 1 | **Slow.** The event cannot have been the clear (the bias phase would have to etch faster than the ICP phase). | Session 3 as planned; expect the event at the old time or not at all |

  The 4-nm grey band is about one within-wafer spread; if σ_F turns out larger than 2 nm, widen it.
- **Go / no-go.** Go if the plasma ran 120 s ± 2 s, step 8 ended with a pressure reading recorded, and the after-map has fit quality above 0.99 at all points. If the ICP fails to light: abort (type 16), Open the pre-saved B1a and run it **on W2 in the same pump-down** (gas only touched the wafer, or a few seconds of bias). No-go (repeat on W3 next session) only if the plasma ran for an unknown or interrupted time, or the after-map failed. If D3 failed, do not run plasma this session unless the professor accepts the manual abort (ICP and Bias screens > Disable RF) as the only abort.
- **Free extra checks.** Do the blue/UV dips at about 105 s repeat? With the fast result they confirm the fringe reading; with the slow result they are start-up chemistry. N2 index 336.9/750.6 at 60 s (Session 1: 1.10). Pressure rise from gas-only to plasma (Session 1: about +14 %).
- **Null result.** If nothing in the OES changes during 120 s, that is expected (the clear is not reached). The null that matters is a dry-test failure (C4): then the automated path must go through renaming or Plasmionique, and the professor must decide early.

### Session 3: the event follows the wafer, or not (W2 re-used) + bare-Si control

- **Objective.** Test H1 directly: a wafer-driven event must come when the *remaining* oxide is gone, not at a fixed time. Get the first bare-Si control and the first seasoning comparison in the same pump-down.
- **Wafers.** W2 (now about 50 to 100 nm thick, mapped at the end of Session 2).
- **Recipe.** B1, step 15 = the **larger** of (thickest of W2's nine points ÷ R + 90 s) and **4:30**, rounded up to 10 s. The 4:30 floor matters: the run must last past 190 to 230 s, where Session 1's event sat, or a chamber transient at that time could not be seen. Example: 70 nm left at 44 nm/min gives 95 + 90 = 3:05, so use 4:30 (about 3 min of silicon over-etch; acceptable on this blanket wafer). If R was slow (under 22 nm/min), the formula gives more than 4:30; use it. Save As `B1_SiO2_FIXEDFLOW_4M30S` (name with the time). Same gas-only target as Session 2.
- **Run 1.** As Session 2. Two snapshots if the snapshot test was clean: one 20 s before the predicted event, one 40 s after (settles line identities and wavelength shift; audit 3.2).
- **Run 2 (same pump-down).** 3 min after run 1, Run B1 again, step 15 = 4:00 (now bare silicon). Leave GV1 where it is; write the gas-only reading.
- **Measure.** Event start and end times in run 1 (703.4/706.9 and 685.3/750.6 ratios, 387.2 nm). Nine-point map after (expected at the bare-Si reference level everywhere). Seasoning indices in runs 1 and 2 (C6).
- **Decision rule.**

| Run 1 event | Run 2 (bare Si) | Reading |
|---|---|---|
| Inside the predicted window (thinnest/R to thickest/R, ±15 %), **nothing** at 190 to 230 s | No comparable step | **Wafer clear confirmed (H1)** for a first-run-after-vent chamber. Endpoint signal = this step. Continue to Session 4. |
| At the predicted time **and** a second step at about 190 s | Any | Two things: the wafer clear plus a first-run chamber transient. The rule's arming must avoid 190 to 230 s, or a conditioning run is needed. Session 4 as planned. |
| Only at about 190 s, not at the predicted time | Also a step near 190 s | **Chamber transient, not first-run-only.** H1 dead. Next: look for a smaller wafer signal; stay at Level C until found. |
| Only at about 190 s, not at the predicted time | No step | **First-run-after-vent chamber effect** (or the Session 2 rate is wrong: check the W2 map). Session 4 becomes a first-run bare-Si control on W1 (5 min, then run 2); the oxide sessions move back one. |
| No event at all, wafer clear by F20 | | Clear is invisible at these channels: check saved spectra for other lines (777 O, 288 Si if added), then fringes. |

- **Go / no-go for Session 4.** Go if run 1 has a recorded event time and the wafer reads at the bare-Si level at nine points.
- **Null result.** "No step on bare Si" is the result you want. "No step on oxide either" means the Session 1 event was not about the wafer and the endpoint search restarts with the spectra.

### Session 4: full-thickness repeat, rule fixed in advance

- **Objective.** Second through-clear at full thickness; test the detection rule written *before* the run ("shadow mode": the rule is computed offline afterwards, the recipe still stops on time).
- **Wafers.** W3.
- **Recipe.** B1, step 15 = (thickest point ÷ R) + 90 s (about 4:40 at 44 nm/min).
- **Before.** Write the rule down (C5) with numbers set from Sessions 2 and 3: arming time, ratio, threshold, persistence, over-etch. Dry test D5 during pump-down.
- **Measure.** As Session 3. Optional run 2 on the bare wafer (second control, second seasoning point).
- **Go / no-go.** Go to Gate 1 if the run has an event time, a nine-point clear map and the rule's offline verdict. No-go (repeat on W4) if the rule's numbers were changed after looking at this run's data.
- **Null result.** The rule does not fire although the event is there: the threshold or arming is wrong, not the signal; reset it from three runs and score again offline.
- **Decision rule / Gate 1.**

| Outcome after Sessions 3 and 4 | Decision |
|---|---|
| Event inside the window in both, absent on both bare-Si runs, rule fires once in each at the right place, never on bare Si | **Level A path.** Score the rule offline on Session 1 too. Session 5 = manual-trigger recipe with the rule in shadow (third validation), **or** an armed automatic stop if the professor accepts Session 1 as the third through-clear (audit 5.6 asks for three plus a control). |
| Same, but the recipe engine cannot read the channels (D1 failed) and no approved fix | **Level B**: manual-trigger recipe with time cap (C4) in Sessions 5 and 6 |
| Event present but timing outside the window in one run | Repeat once (W4) before any automation; check rate scatter |
| No repeatable event | **Level C** (timed etch from the measured rate); spend Sessions 5 and 6 on rate repeatability and the spectra |

### Session 5: third validation run; automatic stop only if the professor arms it

- **Objective.** Default: the manual-trigger recipe (Level B variant below) with the automatic rule computed in shadow; this is the third through-clear validation. Optional (professor's call): the recipe ends the etch by itself on the OES condition, with a fixed over-etch and an operator hard stop.
- **Needs for the armed option:** Gate 1 = Level A; dry tests D1 to D5 passed; Session 1 accepted as a third through-clear; **professor sign-off** of the exact step table. Session 6 follows the same text if Session 5 was not armed.
- **Wafers.** W4.
- **Recipe.** `B1E_SiO2_AUTOSTOP` (C5 structure): arming delay = 0.6 × predicted clear; Wait For condition with persistence; fixed over-etch 60 s; then the normal RF-off steps. Operator timer set to 1.3 × predicted clear; abort = type the RF-off step number into Step (tested in D3).
- **Measure.** Trigger time against the shadow prediction; nine-point map (all at bare-Si level = pass); total time.
- **Pass.** Stops by itself within the window; all nine points clear; no operator abort. **Fail modes and meaning:** fires early (map shows oxide left: threshold too close to drift; widen); never fires (operator stops at 1.3×: channel tags not live or threshold wrong; check the log); fires on an ignition spike (arming delay too short).
- **Level B variant** (if the engine cannot read OES): recipe `B1M_SiO2_MANUAL_TRIGGER`: step 15 = Wait For Duration (1.2 × predicted clear), comment "WATCH 'F 1 emission'; when it drops, type 16"; step 16 = Wait For Duration 01:00 "over-etch"; then RF off. The time cap is built in.

### Session 6: two ignitions on one wafer (auto-stop at an unknown thickness)

- **Objective.** Show the automatic stop works when the starting thickness is *not* known (the real use case), and answer the audit's "two ignitions" question about the chamber.
- **Wafers.** W5. **Dropped first** if no more wafers can be obtained (W5 then goes to Session 9).
- **Recipe.** Run 1: B1 with step 15 = 1:00 (timed). Wait 3 min. Run 2: the automatic-stop recipe.
- **Measure.** Run 2's trigger time should equal (d0 − R × 60 s) ÷ R. Event in run 2 at about 190 s instead = chamber effect.
- **Pass / go.** Trigger inside the window; wafer clear at nine points. Go to the resist work.
- **Fail / no-go.** Early trigger with oxide left, or no trigger (operator stop): blanket oxide stays at Level B in Rev 6; the resist work still goes ahead at Level B/C.
- **Null result.** Run 2 shows no event at all although the wafer cleared: the second ignition changes the signal (conditioned chamber); record it as a limit of the method ("first run after a vent only").

### Week 6 (outside the sessions): make the resist wafers

- **PR-Si (blanket):** bare Si, SPR-type resist, the lab's standard spin and hotplate bake; plus a hard bake (follow the resist datasheet; typically about 110 to 120 C for a few minutes [recall]) so it survives plasma heating. Measure thickness at nine points (F20 resist model on Si [UNVERIFIED that the F20 has one]; otherwise a profilometer once).
- **PR-W6 (patterned oxide):** W6, mapped *before* coating. Use a mask that leaves a **large open area, ideally 50 % or more** (for example one half of the wafer open, or open squares of at least 5 mm so the F20 spot fits inside). Write the open-area fraction. Coat a bare-Si witness at the same time for the resist thickness.
- **Thickness rule:** resist etched about as fast as oxide on this tool (Rev 4: 7.37 against 7.11 nm/min; low trust). So resist must be at least 2 × (oxide thickness × 1.5 over-etch) ≈ 450 nm; about 1 µm is safe.

### Session 7: blanket resist (rate and signature)

- **Objective.** Resist etch rate and what resist does to every channel; the reference trace for Session 8.
- **Wafers.** PR-Si.
- **Recipe.** B1, step 15 = 3:00 (fixed; long enough to see trends, short enough to keep resist).
- **Measure.** Resist thickness before/after (rate, selectivity to oxide from Sessions 2 to 4). Snapshots at +30 s and +150 s. Expect from the literature and archive: H-alpha (656.5) and carbon/oxygen-related windows up; F windows lower (resist consumes fluorine); thin-film fringes from the transparent resist (about one blue cycle per 130 nm of resist removed [INFERRED from λ/2n with n about 1.6]).
- **Optional run 2: O2 ash** (only if O2 is plumbed and approved, section C7). Strips the rest and records an ash endpoint.
- **Decision / go.** Go to Session 8 if the resist rate is known and resist thickness on PR-W6 covers (oxide ÷ R_oxide × 1.3) × R_resist with a factor-2 margin. No-go: re-coat thicker before Session 8.
- **Null result.** No measurable resist removal in 3 min would mean the resist is far more resistant than Rev 4 suggests: good news for patterning.

### Session 8: patterned resist on oxide, through clear

- **Objective.** Can the oxide clear be seen through the resist?
- **Wafers.** PR-W6.
- **Recipe.** B1, step 15 = (thickest oxide ÷ R_oxide) × 1.3, provided the resist budget allows it (check with Session 7's resist rate).
- **Measure.** OES compared with Session 7's trace and with the blanket-oxide traces (reference subtraction, lit review 3.3). Open-pad oxide by F20 after; step height after strip by profilometer (one booking; this is where professor/tech time is worth it, because it also gives the silicon over-etch).
- **Expected signature [INFERRED].** If the blanket clear gives about 20 % in F/Ar, a first guess for open fraction *a* is about 20 % × *a* (10 % at half open, 2 % at 10 % open), on top of a resist-loaded, drifting background. The literature puts the usable open-area limit anywhere from 30 % down to under 1 %, tool-specific (lit review 3.3). Rev 4 reported the CO method failing with resist.
- **Go / no-go.** Valid run if the open pads read at the bare-Si level and resist remains everywhere it should (look before strip). No-go (no endpoint conclusion) if resist failed (burnt, reticulated, gone): note the bake and thickness and treat it as a resist-process result.
- **Null result.** Open pads clear but no OES step: the oxide signal is below the resist-loaded drift at this open fraction. That is a real, publishable limit for Rev 6 (Level C for PR on oxide), not a failed session.
- **Gate 2.** Step at least 3 times the drift over its own width: Level B (or A if Session 9 can test it). Otherwise **Level C** for PR on oxide: measured rates, stated over-etch, OES logged as a health check. Say so plainly in Rev 6.

### Session 9: PR on oxide with endpoint, or the best remaining run

- With a spare oxide wafer: a second patterned wafer with the Level A or B procedure from Gate 2.
- Without one: the most valuable remaining item from C7.
- In either case: someone who did not write Rev 6 follows its endpoint section while you watch and say nothing.
- **Go / pass.** The second patterned run triggers (or the operator calls it) inside the window and the open pads are clear. **Null result:** no trigger with clear pads confirms Level C for PR on oxide.

### Session 10: buffer and hand-over

Whatever slipped; final recipes saved under names that state their time; data index; a short "next student" list. **Pass:** Rev 6 draft with the endpoint level reached for each use, sent to the professor. No new experiment unless a slipped one needs it.

---

## C4. The automated-endpoint machinery: what PLASMICON can do, and the dry tests

**Documented [manual pp. 41-42, 49-53]:**

- OES Capture streams named channel intensities to PLASMICON over TCP; PLASMICON can use them "in alarms, recipes, or graphs". "A very typical application would be a recipe step waiting for a certain ratio between two specific lines."
- **"Only channel names CH1 to CH10 are available to the recipe engine. Therefore, if a channel is to be used in a recipe, it should be named CHn."** Our channels have custom names ("F 1 emission" and so on). So by the manual, **the recipe engine probably cannot see them**. Whether it can is untested and is the first dry test.
- Wait For has three condition types: Duration, Tag Value (equal, not equal, greater, less), Expression (with && || < > <= >= == != + - * / ^).
- For a condition step, "the time will start counting down once the specified condition is within its deadband" (p. 49). This may be a built-in persistence timer [UNVERIFIED].
- The Step box "can be changed by the user to skip steps" (p. 49). This is the abort and the manual trigger.
- Set Tag steps can take a value from an expression ("Expr").
- No documented maximum-time limit, smoothing or latch.

**What we know from Session 1 [MEASURED]:** PLASMICON **keeps the last OES value when the scan stops**, so a dead OES link looks like a steady signal and an endpoint condition would never fire. The OES COMM alarm is shelved. The hard stop must not depend on the OES.

### Dry tests (Session 2 pump-down; no gas, no RF; nothing at risk)

Build the test recipe with **New** (never by editing B1). Add two harmless last steps, ICP Output Enable = FALSE and Bias Output Enable = FALSE, because the manual says the last step must leave the tool safe (p. 50). Name it `TEST_WAITFOR_DRY`. OES Capture scanning in the dark. No lamp is needed: the dark offsets (+3 to +54 counts) make "greater than a large negative number" always true and "greater than 60000" never true.

| Test | Steps | Pass means | If it fails |
|---|---|---|---|
| **D1. Can the engine see the channels?** (read-only) | Edit > Add Wait For > Expression > open the Expression Builder. Photograph the whole tag list, scrolling. Look for (a) OES tags under the custom names (for example `OES::F 1 EMISSION`), (b) `CH1`..`CH10` tags, (c) any timer or elapsed-time tag, (d) `PRES_CTL` tags. Cancel. | Custom-named OES tags listed: the automated path is open. | Only CH1..CH10 listed (and NaN): the engine needs CHn names. See "If D1 fails". |
| **D2. Always-true and never-true** | Step 0 Notify "start"; step 1 Wait For Expression `<OES tag> > -1000`; step 2 Notify "true passed"; step 3 Wait For Expression `<OES tag> > 60000`; step 4 Notify "should not appear"; steps 5-6 RF enables FALSE. Run. | Step 1 passes at once, step 3 holds. The syntax and the live tag work. | Note the error text; photograph. |
| **D3. Abort, manual trigger and Pause (does not need D1; required before any B1 plasma)** | Build it on plain **Duration** steps so it works whatever D1 shows: step 0 Notify "start"; step 1 Wait For Duration 05:00; step 2 Notify "jumped"; steps 3-4 RF enables FALSE. Run. In step 1, tap **Pause**: does the countdown stop? Continue. Then type **2** into the Step box. Then run again and in step 1 press **Stop**. | Typing a step number jumps forward (manual trigger and abort both work); Pause holds a Duration step (then the GV1 hold in B1 can be extended). Note what Stop leaves on (in a real run Stop may leave RF on, which is why "type the RF-off step" is the abort). | If typing does not jump: the abort is ICP and Bias screens > Disable RF, then flows 0, then Stop. Write it on the run sheet and tell the professor before running B1. |
| **D4. Persistence and dead link** | Step 1 as Tag Value "greater than -1000" with a time of 10 s, if the editor has a time field: does the countdown start, and does it reset if the condition goes false? Then, held in step 3, press Stop Scan in OES Capture: does the tag freeze, go NaN or zero, and does OES COMM trip? Restart the scan. | Built-in persistence exists; dead-link behaviour known. | No time field: persistence = repeat the condition after a 3 s wait (C5). |
| **D5. Self-reference (later, Session 4)** | Only valid with PID off. Set Tag `PRES_CTL Pressure SV` with Expr = (ratio of two OES tags) × 0.001; then Wait For Expression `ratio < 0.9 × SV × 1000`. Check values on the Gas screen. | A per-run baseline can be stored, so the threshold can be "10 % below this run's own level". | Use an absolute threshold set from Sessions 3 and 4. |

**If D1 fails (engine sees only CH1..CH10):**

1. **Level B first** (no renaming needed): manual-trigger recipe with time cap (Session 5 variant). This already counts as a written, repeatable endpoint procedure.
2. **Ask Plasmionique** whether the recipe engine can address custom-named OES tags or a newer build allows it.
3. **Renaming two spare rows to CH1 and CH2** breaks a project hard rule ("never rename/add/reorder") and once crashed the PLASMICON graph. It can only be a **professor-approved, pumps-off test**: photograph every OES and PLASMICON config screen; copy `C:\ProgramData\Plasmionique\FLRIE300-C\` and the recipe folder to USB; follow SOP 5.9 (remove the channel from the PLASMICON OES graph before renaming); rename only the two unused rows ("H-beta", "CO-related2"); check the graph opens and the data log still writes; have a restore path. Never with a pump running. Not a step in this plan unless he says yes.

---

## C5. The detection rule, from the data we have (provisional: one run)

From Session 1 (analysis B `ratio_metrics.csv`, audit 3.2):

| Signal | Step at the event | Late drift (about 10 min) | Short-term scatter | Problem |
|---|---|---|---|---|
| 703.4 / 706.9 ("F/Ar", wavelength-matched, fringes cancel) | −20 to −23 % in about 30 s | −20 % | about 1.2 % point-to-point, 0.26 % on 30 s means | A fixed level rule fires on drift alone |
| 685.3 / 750.6 | −19 to −23 % | −36 % | similar | Worse drift (nitrogen-like background) |
| 387.2 / 336.9 | +53 % | +2.5 % | about 0.5 % | Cleanest two-level signal, **but both windows depend on the nitrogen-like emitter Task B is trying to remove**. Shadow / cross-check only. |

**Primary rule (to be fixed after Sessions 2 and 3):** 703.4 / 706.9 falling, as a *relative* drop against the run's own level at arming time.

PLASMICON structure (no step-number changes before step 15; insert the new steps after 14 and write the new number of "RF off" on the run sheet):

1. Wait For Duration **T_arm = 0.6 × predicted clear (thinnest point)**. Skips ignition and the 90 s blue/UV start-up. It does not skip the matching-network activity seen at 141 to 252 s in Session 1, which overlapped the event; the persistence check and the ratio have to handle that.
2. (If D5 passed) Set Tag SV ← current ratio × 0.001 (stores this run's baseline).
3. Wait For Expression: ratio < 0.90 × baseline (or an absolute threshold from Sessions 3 and 4). 10 % is half the step and about 8 times the point scatter; drift adds about 2 % per minute between arming and the clear.
4. Persistence: either the built-in condition time (D4) of 5 s, or Wait For Duration 3 s then the same Expression again.
5. Wait For Duration **over-etch 60 s** (about 35 s for the rest of the clear across the wafer, as the Session 1 ramp, plus 25 s margin; resize from the nine-point spread).
6. The normal RF-off and gas-off steps.

**Hard stop:** the operator's timer at 1.3 × predicted clear, abort by typing the RF-off step number (D3). Unshelve the water alarms and OES COMM for automated runs (shelving status needs the professor's policy).

**What would make the rule fail:** a chamber with less nitrogen (the F windows may behave differently); a rate change that moves the clear before the arming time (arming at 0.6 × leaves a 40 % margin); an OES dropout (frozen value: hard stop).

**Levels kept from the roadmap:** A = automatic stop (needs 3 matching through-clears + a bare-Si control where the rule never fires, + professor sign-off); B = operator-called with a timed cap; C = timed from the measured rate (thickness ÷ rate × 1.3).

---

## C6. Seasoning: separating chamber state from a real rate change

**What can be separated, and what cannot.** The new-turbo question cannot be tested directly (there is no old turbo). A pump cannot change the etch at fixed flow and pressure except by how dry the chamber gets and where GV1 ends up (`ARCHIVE_LESSONS.md` section 4). So the question becomes: **does the rate or the signal depend on chamber dryness or wall history?** Part of "faster than before" may also be bookkeeping: the bias-only phase and CW versus pulsed bias (audit 3.5).

**Design (no extra wafers):**

| Comparison | Where | Same wafer? | What it isolates |
|---|---|---|---|
| Run 1 (first after vent) vs run 2 (chamber once-used, no vent) | Sessions 3, 4 (bare W2, W3 after clearing) | Yes, bare Si in both | Wall/adsorbate change caused by one plasma, with the wafer surface held constant |
| First runs across sessions | Every session | No | Day-to-day chamber state; plot each index against base pressure, pump time and days since last use |
| Rate vs chamber indices | Sessions 2 to 6 | No | Whether rate tracks dryness (only a correlation; 4 to 5 points) |
| Gas-on at 3e-4 vs 1e-4 | Optional, only if rates scatter more than 15 % | Different wafers | Direct dryness effect on rate (costs a wafer) |

**Metrics, every run:**

1. N2-like index 336.9 / 750.6 at +60 s (Session 1: 1.10; 0.85 at 4 min; 0.39 at RF off).
2. H index 656.5 / 750.6 at +60 s (water/hydrogen).
3. F/Ar level 703.4 / 706.9 at +60 s, and its slope from +60 to +150 s.
4. Brightness: 750.6 nm counts at +60 s (same exposure).
5. Pressure rise from gas-only to plasma at +30 s (with PID off this is a chamber measurement).
6. DC bias (photo) and final match positions.
7. Base pressure, minutes from turbo start to gas-on, rate of rise if measured, days since the tool was last used and by whom (if known).

**Reading it.** If run 2 differs from run 1 by much more than run-to-run scatter of first runs, the first run after a vent is special, and the endpoint rule must be tuned on first runs (which every real user's run is). If rate tracks the N2 or H index across sessions, chamber dryness matters and the SOP should fix the pump-down end point.

---

## C7. Other common RIE uses worth documenting for future groups

Ranked by value per cost. All need the professor's agreement where a new gas or recipe is involved.

| Use | Why it helps future groups | Cost | Fits where |
|---|---|---|---|
| **O2 resist ash / descum** | Probably the easiest automated OES endpoint on any tool: when resist is gone, carbon-, hydrogen- and OH-related emission falls and atomic oxygen (777 nm) rises, a large signal [recall]. A good way to prove the Wait For machinery even if the oxide signal stays weak. Also strips the Session 8 resist for the step-height measurement. The mechanical pump has inert oil, compatible with O2 [DOCUMENTED p. 7]. | Needs O2 plumbed on the manifold (MFC03 is calibrated for O2, 20 sccm) and approval | Run 2 of Sessions 7 and 8 |
| **Turbo spin-down, pump-down, rate of rise** | Tool-health numbers nobody has | Free | Session 2 onwards |
| **Resist etch rate and selectivity table** | Every patterning user needs it | In the plan | Session 7 |
| **Silicon etch depth in CF4/Ar (over-etch)** | Selectivity Si : SiO2 for this recipe; tells users how much silicon an over-etch costs | One profilometer booking | Session 8 |
| **A chamber-conditioning recipe** (short Ar or O2 plasma on a dummy wafer) with its OES "clean chamber" fingerprint | Run-to-run reproducibility for everyone | One run | Session 9 or 10 |
| **CW versus pulsed bias rate** (the old SOP's 30 Hz) | Explains the historical rate spread | One oxide wafer | Only if a wafer is spare |
| **Silicon nitride etch** | Common request | Needs nitride wafers | Ask |

---

## C8. Changes this file makes to earlier plans

- Replaces "PID stays on" (roadmap rule 1, confound table; `ARCHIVE_LESSONS.md` section 5; audit 5.3 "nothing else changes") with recipe B1's fixed flow. Reason in `PID_AND_CONFOUND_CONTROL.md` A4.
- Replaces the hand-timed "close GV1 quickly" instruction (notebook section 13 item 15; CLAUDE.md Session 2 line) with a recipe-timed hold and a bias-only phase under 1 s. **The 20 s / 60 s read-out bands in CLAUDE.md and the notebook no longer apply; use the Session 2 table in C3.**
- Session 3 re-uses the Session 2 wafer instead of a fresh one (better test, one wafer saved).
- The dry tests move from week 5 to Session 2, because the automated stop is the success criterion and they cost nothing.
- Proposed SOP Rev 6 change-log items are listed in `PID_AND_CONFOUND_CONTROL.md` B5; nothing was added to the change log itself.

---

## D. Questions still needed (prioritised)

**For the professor (before Session 2):**

1. **Turbo start at about 1 mTorr.** SOP Rev 5 2.2 says never above 0.5 mTorr and "never deviate without approval from staff"; the manual allows below 1 mTorr. Written OK, or keep waiting for the 5e-4 reading?
2. **Recipe B1** (bias off while GV1 is set, bias on under 1 s before ICP, PID off, 2-minute timed GV1 hold, gas-only target 8 mTorr). OK as the Session 2 recipe? If PID must stay on, B1p.
3. **Dry test recipe** with only Notify and Wait For steps, run during pump-down with no gas and no RF. OK?
4. **If D1 shows the engine sees only CH1..CH10:** may two unused channel rows be renamed in a backed-up, pumps-off test, or should we ask Plasmionique? (Breaks a current project rule.)
5. **Alarm shelving policy** for automated runs (WATER FLOW, WATER TEMP, OES COMM).
6. **Rate-of-rise test** and adding a **DC-bias column** to the shared data log: OK?

**For the student:**

7. **Wafers:** can you get 2 or 3 more oxide wafers of similar thickness, or grow oxide (a thicker one, 300 nm or more, would also test the fringe idea)? How many bare Si wafers?
8. **Is O2 plumbed** to a manifold channel (which one)? Who must approve an O2 run?
9. **Session length:** can any session run about 4.5 hours (two pump-downs, two wafers)?
10. **Profilometer:** worth one booking for Session 8 (step height after strip gives oxide plus silicon over-etch).
11. **Between two runs on the same wafer**, does the lab require the 3-minute Ar purge, or only before opening the chamber?
12. Still open from the audit and cheap to answer in Session 2 by photo: where the fibre enters (angle), what the wafer sits on, the Scan Setup exposure.
