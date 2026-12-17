# Session 3 | Find the transition and measure what follows

**Plan v3, recipe v2 unchanged • 15 Dec 2026.** Replaces the earlier 120 s W2 proposal, the Dec 9 210–240 s advice and the earlier two-run plan. Use [four-page packet](SESSION_3_PACKET.pdf) and [B1 comparison sheet](../recipes/B1_S03_LOCK.md). Authorized operator follows current lab SOP. Student owns measurement, with access and training appropriate to each instrument.

**One deliberate overetch on sacrificial W2. Use the saved Dec 9 B1 copy, 120 s gas-only hold at step 8, 270 s process at step 15.** Keep 25 CF₄ / 5 Ar sccm fixed, PID off from entry, 100 W ICP / 20 W continuous bias, bias after the hold. No added tail. No automatic OES command, flow sweep, tuning or second plasma. Get the pre/post evidence and an implementation decision this session.

**New measurement question.** Does 451/420 reject drift while preserving the oxide transition? Use existing data rows 9 and 12, with row 1 as a second reference. No channel changes or extra plasma. Keep W2 unmasked. [Breakthrough and silicon-loss study](../research/BREAKTHROUGH_AND_SILICON_LOSS.md).

## Before the slot

- Reserve F20 and ellipsometer time and a known Si reference. Request a step-height standard, profilometer training, optional AFM access and mask planning for the next matched wafers. Check whether center and radial pads can accommodate both the optical spot and a registered profile. Inventory usable oxide thicknesses, Si controls and matched witness stock. [Student protocol](../handoff/SESSION_3_CONTROL_ASSIGNMENT.md) includes alternatives.
- Bring the approved SOP, local operating limits, shutdown and abnormal response. Confirm W2 is expendable. The longer time intentionally risks substrate loss and cannot be transferred to devices. Record thermal and gas-use limits, last chamber use and whether the operator can safely manage a timed handoff. Resolve any SOP conflict with the responsible lab contact before affected actions.
- Prepare dated folders for originals and analysis. ID format YYYYMMDD_S03_W2_R01. Assign operator and observer. Agree to read the gas-only and plasma times back separately. If possible arrange a non-actuating controller test slot before S4. Protect the plasma slot from software experiments.

## Three-hour clock

| Minutes | Operator | Student |
|---|---|---|
| 0–10 | Check roles, warm-up per SOP, current state, response path and W2 identity. Open B1 and preserve source. | Write PC clock, sketch flat and site numbering. Read back the question. |
| 10–30 | Verify baseline, reference and W2 map. Capture source and reopened copy. Start preparation on schedule. | Collect paired repeated readings at center and #7, #8, #9 with coordinates. If time is tight, prioritize center and #9. Record scores and spectra. |
| 30–105 | One pump-down. Attend equipment. Use available idle time for the recipe comparison, mode checks and data proof. Confirm native log and separate OES disk records advance. Inspect recipe tag availability read-only when feasible. | Predict the ordering of early and late sites. Identify three sites for independent metrology. No obligation to operate PLASMICON. |
| 105–115 | Only if ready by minute 105, one timed run. Allow for gas steps, 2 min hold, 4.5 min process and end sequence. Follow actual state, not the schedule. | Note pressure at end of hold and +10/+30 s. Record RF edges, step clocks, alarms, DC bias if available. Observe both time windows without calling a stop from an unvalidated trace. |
| 115–145 | Approved shutdown, purge and unload. When safe export Trend first, then RF, pressure, flows and OES. | Check copied filenames, complete timestamps, nonempty channels and end evidence. Record actual shutdown duration. |
| 145–170 | Repeat reference and same nine sites including failures. Preserve raw spectra. | File a blinded wafer verdict before seeing the trigger calculation. Reserve independent confirmation if outside slot. |
| 170–180 | Sign out per SOP, verify copies and set S4 branch. | Give one finding and one unresolved question. Save measurement sheet. |

These are planning allowances. Shorten the available experiment window if local closeout requires more time. If unready at minute 105, use the non-plasma branch. Never accelerate shutdown. If already committed, prioritize safe closeout and defer data analysis.

## Protect the one chance at a trace

- Check current DATALOG and separate OES CSV by two advancing timestamps in readable copies or a demonstrated equivalent. File icon, stale name or size alone cannot verify recording. Confirm changing inputs on both displays. Record all twelve stored wavelengths and scan settings. At minimum protect 703.4, 706.9, 685.3, 750.6, 387.2 and 336.9 nm. Preserve 451.0 and 420.0 in the OES disk log and Trend. Flag clipping or a missing channel separately. This secondary comparison does not control the run. A changing dark reading does not prove a correct plasma map.
- Before spending W2, demonstrate a backup for pressure, flow, power timing and OES if the native log is unavailable. Protect the OES disk file even if the graph looks good. S2 graph exports lost both main numerators. Prefer the native log including enable flags and matching positions. When safe, preserve the Trend buffer promptly (~30 min in S1), then graph backups (~1 h in S2). Right-click export, paste each graph as a separate text file. Inspect start/end, units, blank columns and repeated timestamps. Never change names or graph order to rescue an active run.
- For each day preserve the .rcp or overlapping photos, modes, manifold selection as verified by operator, PC clock offset, acquisition settings, start/end reason, pressure, MFC readbacks, matching, DC bias evidence where available and optical geometry. Keep credentials out. For S3 record a time-stamped visual indication of each output and light loss if permitted. A dark chamber alone cannot prove both RF sources off.
- During an approved idle check, record installed versions, exact recipe-visible names, independent timeout, new-sample information and history functions. Cancel without saving. Open the vendor questions in the [roadmap](../research/ENDPOINT_ROADMAP_S03_S10.md) if unclear. Any executed test belongs in a separate, non-actuating setup.

## Predictions to sign before Run

Use remeasured W2 sites for the new forecast. Keep the previous forecast alongside it. From S2, 76.73 nm / 0.7605 nm/s ≈ 101 s. Reusing each site's local rate gives **90.7–119.5 s** at originally inferred locations. Scaling all rates to 80% gives 113–149 s. These are scenarios. A constant mean rate below ~17 nm/min would leave average oxide at 270 s. Storage and restart history differ.

- Anchor to first RF1 enable, record first light, RF2 and step 15 separately. Freeze a 60 s arming time for comparison. Inspect 0–60 startup, 60–150 early transition, 150–188 persistence, 188–226 competing late event and 226–270 recovery. Record all changes, including outside these intervals. Preserve the raw trace around each.
- Score A, B and C as written in the [roadmap](../research/ENDPOINT_ROADMAP_S03_S10.md). Keep threshold entry, confirmed call, and actual RF-off time separate. Do not infer clear time by dividing through-etch loss by total dwell. Mark an early call followed by a late transition as ambiguous until controlled.
- After the independent film verdict, run the updated challenge.py on the disk CSV. Review raw 451.0, 420.0 and 750.6 nm counts and both ratios for the early and late windows. Record cancellation, drift or a persistent feature and compare with the S4 Si control. Keep this exploratory. No cutoffs are set from W2.
- **Earlier sustained event and accepted wafer** supports thickness sensitivity. Next use a separately identified Si control. **Late only or two events** prioritizes the same control, matched startup and checks of pressure, matching and bias. **Residual film** makes this a removal measurement at valid sites only. Revisit metrology and rates. **No signal despite accepted film** triggers channel, timing and slope review. **Invalid data or timing** makes the run inconclusive, with the failure retained. An expended W2 cannot be reset by relabeling a repeat.
- **No-plasma branch** — Recheck actual source and shutdown, test copies and reference fits, complete cross-instrument registration and schedule the control-path proof. Keep W2. Spend S10 contingency on the displaced run. Do not count an offline replay as a physical endpoint.

Leave with a one-page memo giving the lead's signal verdict, student's independent map verdict, one piece of contrary evidence, the next decision and a specific SOP correction.
