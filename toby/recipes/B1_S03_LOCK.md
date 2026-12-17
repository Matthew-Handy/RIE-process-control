# B1 S03 v2 | Sacrificial W2 through-etch

**Frozen intent • 15 Dec 2026 • FLRIE300-C • one load, one timed process, no endpoint command.** This sheet defines what to check on the installed tool. No native .rcp was found in the project. Use the saved Dec 9 B1 as the source. The [older photo](../data/2026-12-02_initial_state/05_recipe_scrolled.jpg) shows the **pre-B1** version. The [Dec 9 notebook](../lab_sessions/2026-12-09.md) reports verification through 17. Its 18–24 were unseen. Do not reconstruct a missing shutdown from memory.

## The one edit

1. With the sequencer idle, open **b1_sIo2_fixedflow_2min**. Check the actual name, saved state and full table. Capture overlapping views of 0–14 and 12–24, active loops and duration dialogs. Avoid credentials. Preserve original .rcp if local file access permits. Resolve differences before using the recipe.
2. Use **Save As** to create **B1_S03_W2_270s_v2**. Verify the new name. Recipe → Edit → double-click **15 Do process**. Keep Wait For / Duration. Change **02:00.00 to 04:30.00** in the minutes/seconds display. Verify 270 seconds in the editor's actual units. **Step 8 stays 02:00.00.** Preserve all other rows, comments and ordering. Commit the copy, reopen it and repeat the two views. Check no unsaved marker, loop or unexpected step. A second person reads back the two times and RF order.
3. Compare every source and copy row. Verify shutdown against the established lab procedure and the loaded source. The table below is a check against transcription errors. Stop the comparison on a mismatch, retain evidence and reconcile the correct local version before processing. Do not use the Dec 2 recipe, B1a, a step jump or a second ignition as a workaround.

| Step | Expected on reopened S03 copy | Why it matters |
|---|---|---|
| 0, 1 | VE04 open, then VE01 open | Existing B1 path |
| 2, 3 | MFC01 SV 5 sccm Ar, MFC04 SV 25 sccm CF₄ | Verify actual manifold selection separately |
| 4, 5, 6 | Wait MFC01 PV == 5, RF2 power SV 20 W, wait MFC04 PV == 25 | SV alone does not turn on RF. Record actual flow readings |
| 7 | RF2 output enable FALSE | Retains Dec 9 timing change |
| 8 | Wait For Duration **02:00.00**. Gas only, manual GV1 target **8.0 mTorr** | Timer advances regardless of pressure. No 10 mTorr pressure condition |
| 9 | RF2 output enable TRUE | Bias follows hold, precedes ICP. No extra bias dwell |
| 10 | PRES_CTL PID enable FALSE | No pressure SV write in row 9 |
| 11, 12 | MATCH1 and MATCH2 Auto Tune TRUE | No matching change |
| 13, 14 | RF1 power SV 100 W, RF1 output enable TRUE | Record actual RF1 clock separately |
| **15** | **Wait For Duration 04:30.00** | Only edited row. No optical wait or added tail |
| 16, 17 | RF1 output FALSE, RF2 output FALSE | Verify both off markers independently |
| 18 | PID FALSE | Expected legacy shutdown, verify Dec 9 source |
| 19, 20 | MFC01 SV 0, MFC04 SV 0 | Verify source |
| 21, 22 | Wait MFC01 PV == 0, then MFC04 PV == 0 | Verify source and actual readings |
| 23, 24 | VE01 closed, VE04 closed | Verify source and final state |

## Preconditions the step table cannot supply

- Use only identified, expendable 100 mm W2 with no device or junction at risk, acceptable silicon exposure and stack compatible with lab rules. If W2 or its history is uncertain, reserve the slot for metrology and controller qualification. Do not apply 270 s to a product wafer.
- Confirm authorized operating conditions under the current approved SOP, including pump and gauge state, cooling, alarms, operator stop procedure, recovery and purge. Check both RF outputs initially off, both pulsing toggles off, matching auto, **PID already disabled before Run**, plasma absent and unused flows off. Step 10 comes too late to guarantee fixed flow during the hold. Record the 40 mm position and 20 °C chiller setting separately. Do not change shared gain, alarm, interlock or graph configuration.
- Use the Dec 9 gas-only hold with the established SOP handoff. Aim for indicated 8.0 mTorr, record last adjustment, final hold and early plasma readings. The old 7.5–8.5 range is a matching aim, not a safety limit. Do not chase 10 mTorr or retune once plasma begins. Step 8 does not wait for operator readiness. Before starting, establish how the authorized operator can prevent automatic progression if readiness fails. If that path or the applicable limits are unresolved, defer the plasma. Use the approved response for deviations. Stop/Pause alone and a typed step number are unverified.
- Keep the Dec 9 12 rows in order, seven-pixel Average, unchanged names. Stored wavelengths in nm are 750.6, 685.3, 336.9, 703.4, 656.5, 700.6, 297.7, 439.4, 451.0, 387.2, 706.9, 420.0. Record actual exposure, averaging, dark/background, saturation status and fiber geometry. Exposure history is incomplete. Preserve current comparable settings and flag differences.
- Record separate tool-clock times for step 8 start/end, RF2, RF1, step 15 entry/exit, each output off, optical extinction and stop cause. A 270 s dwell does not certify 270 s total RF exposure.

## Why this change is defensible

Same gases, setpoints, geometry, continuous modes and flow strategy as intended in B1. The added 150 s extends exposure and total gas use by 62.5 standard cm³ CF₄ and 12.5 standard cm³ Ar at command values. The commanded RF power × added time is 18 kJ across the two generators. This is neither wafer heat nor measured delivered energy. Dec 2 logged about 829 s of RF1 enable at the same nominal powers, with different gas-control history. This establishes precedent for duration, without certifying a thermal limit. Confirm local duty, cooling and process limits cover this run. The manual flags RF heating (p. 54), distinguishes shelving from disabling (p. 48) and warns final states persist (p. 50). No routine change to safety logic is needed. No evidence here establishes a guarantee against damage.

**Release record** — Source ID ____ Copy ID ____ Source/copy photos ____ Verified 18–24 ____ Only row 15 changed ____ Initial modes ____ Operator / read-back ____ Date ____ Deviations ____ Actual end state ____.

[Lab plan](../lab_sessions/SESSION_3_PLAN.md) · [Evidence and premortem](../research/ENDPOINT_ROADMAP_S03_S10.md) · [Tool manual, pp. 39, 42, 48–56](../handoff/RIE_ProcessControl_StarterPack/reference/FLRIE300C_Operation_Manual_Plasmionique.pdf)
