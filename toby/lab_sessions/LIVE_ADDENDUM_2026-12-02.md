# LIVE ADDENDUM, 2026-12-02 (overrides SESSION_1_PLAN where they differ)

Based on your 11 photos (9:28-9:31). SOP safety rules still win. Tool as found: software up, admin logged in, chiller OFF (0.00 L/min), MECH1 off, chamber not pumped, OES not scanning. Nothing is pumping, so **do all software edits now**.

## 0. Do NOT
- Do not press **Save** in Recipe (the `*` means unsaved edits; Save would overwrite the shared recipe). Use **Save As** only.
- Do not rename, add, delete or reorder OES channels. Wavelength and window only.
- Do not open Graph Page Setup. Do not press the red stop on the Graphs page (the data log is already running).
- Do not Logout / Exit PLASMICON. Do not open the H2 tank.
- Do not turn RF Pulsing on (section 5).

## 1. Chiller and alarms (2 min)
1. Chiller power on, press start. Home screen bottom right: **Flow >= 2.0 L/min, Temp 17-28 C**. If not, no RF today.
2. **Alarms > ACK All Alarms.** WATER FLOW should change TRIPPED -> CLEAR. Write down whether GAS FLOW also clears. If GAS FLOW stays TRIPPED with all flows at 0, ACK again right before Run and note what it does once gas flows.
3. WATER FLOW, WATER TEMP, GAS FLOW, DOOR, OES COMM are **SHELVED** (muted). Assume the automatic RF cut-off on water loss may NOT work today.
   - Recommended: once flow reads >= 2.0, select WATER FLOW, tap the Shelve/Unshelve button so it reads UNSHELVED; same for WATER TEMP. Write down that you did. Put them back to SHELVED at power-down (as found).
   - If you leave them shelved: look at Flow/Temp **every minute** while RF is on. Flow < 2.0 or temp out of range = stop the recipe yourself.
   - DOOR shelved: the lid interlock alarm is muted. RF cable off before opening, always.
   - OES COMM shelved: PLASMICON will not tell you if OES Capture dies. Check the OES traces are moving at every round.

## 2. Gases: what is physically on MFC01? (3 min, before pump-down)
The Gas screen labels (MFC01 "Ar (200 sccm)", MFC02 "N2 (100)", MFC03 "O2 (20)", MFC04 "CF4 (50)") are the **factory calibration gas and full scale** of each controller (same list as SOP 5.8). They do not show what is plumbed.

The recipe sends **5 sccm through VE01/MFC01 and calls it Ar**, and 25 sccm CF4 through VE04/MFC04. SOP Rev 5 text says MFC01 is the H2 line and Ar is on MFC03. Both cannot be true; the manifold decides.

1. Tank room: open **N2, Ar, CF4** a quarter turn. **H2 stays closed.** Regulators untouched.
2. At the gas manifold, read the labels/handles: which source feeds **CH1** and which feeds **CH4**. Photograph the manifold.
3. Needed today: **CH1 = Ar, CH4 = CF4.** Write on the run sheet what CH1, CH2, CH3, CH4 are each set to.
4. If CH1 is set to H2 or closed: set that manifold valve to Ar. **CH4 is likely on Ar or closed** (the SOP power-down flush puts the CF4 line on Ar, then closes all manifold valves): set it to CF4. The SOP allows setting manifold valves per recipe; regulators stay untouched. If you cannot tell what a handle selects, do not guess: no plasma, do the no-plasma tests only.
5. A closed H2 tank is not proof: the line can still hold enough gas to feed 5 sccm for minutes. Only the manifold reading and the OES check below count.
6. OES cross-check in the first minute of plasma (stop the recipe if either fails):
   - "Ar 1 reference" (750.3) strong, and "H-alpha" (656.3) clearly smaller. H-alpha as big as argon = hydrogen getting in.
   - "F 1 emission" (703.4) and "F-2" (685.6) clearly above zero. Strong argon with no fluorine = CH4 is not CF4.

## 3. OES Capture channels (now, pumps off)
Photo 11 is your "before". Evidence from photos 9 and 11: PLASMICON's OES graph lists the same 12 custom names that OES Capture has, and the page opens without error. So custom names work **as long as both programs keep the exact same names**. Keep every name. Change only Wavelength and Window Size, in Edit > Channel Log Setup.

**The names will not match what the row measures. That is intended. The table below is the truth; the names are just labels PLASMICON needs.**

| Row (name, DO NOT EDIT) | As found | Type this | Window | What it really measures today |
|---|---|---|---|---|
| Ar 1 reference | 525.8 / 7 | **750.3** | 7 px, Average | Ar reference (red) |
| F-2 | 810.9 / 7 | **685.6** | 7 | F, second line |
| OH-related | 777.0 / 7 | **336.9** | 7 | N2 (air leak). NOT OH |
| F 1 emission | 558.9 / 7 | **703.4** | 7 | F, main line |
| H-alpha | 844.4 / 7 | **656.3** | 7 | H (water, or H2 getting in) |
| H-beta | 179.8 / 1 | leave (optional: 777.0, 7 px) | | unused (optional: O atom. NOT H-beta) |
| CO-related1 | 179.8 / 1 | **297.5** | 7 | CO candidate (oxide product) |
| SiF candidate | 179.8 / 1 | **439.6** | 7 | SiF or Ar ion, undecided |
| CO-related2 | 179.8 / 1 | leave | | **unused, ignore its numbers** |
| CH-related | 179.8 / 1 | **387.4** | 7 | CN (N + C). NOT CH |
| Ar | 179.8 / 1 | **706.6** | 7 | Ar, partner for the F lines |
| Ar/Siox | 179.8 / 1 | **420.0** | 7 | Ar (blue), fringe channel |

Plan-name translation for the rest of today: CH1 = "Ar 1 reference", CH2 = "Ar", CH3 = "F 1 emission", CH4 = "F-2", CH5 = "CO-related1", CH6 = "Ar/Siox", CH7 = "SiF candidate", CH8 = "OH-related", CH9 = "H-alpha", CH10 = "CH-related".

Then continue plan Block B as written: Log Interval 1 s, new Log File `OES_2026-12-02_S1.csv`, Enable Logging, Scan Setup 500 ms / 10 scans, Subtract Dark Current stays ticked, Box Car stays unticked, Saturation Level 65535 (do not change), Start Scan, Get Background, Scans = 2, Start Scan.

**Record the mapping:** photograph Table View after editing; this file is the written record (copy the table into `lab_sessions/2026-12-02.md` tonight, with any value you typed differently). The CSV headers will carry the misleading names, so write "see mapping 2026-12-02" on the run sheet.

**Confirm PLASMICON picked it up (1 min):**
1. OES Capture Table View: Intensity shows numbers, not NaN (near zero in the dark for used rows).
2. PLASMICON > Graphs > OES: legend still shows the same 12 names, the value boxes on the right change from NaN to numbers, traces start drawing. No error popup.
3. If an error appears: put wavelengths back from photo 11. Only if that fails, restart the FLRIE300-C program **now, while no pump is on**.
4. Device is "LR2B4.0 c.N 2568" (an ASEQ LR2-type unit, not Ocean Optics). 179.8 nm looks like its lower limit.

**Snapshots:** unchanged from the plan. Take none before the baseline log copy (E3 step 1). In the run, one per 5-min round only if the E3 test shows the log rate is unaffected; otherwise 3 total (1 min in, middle, 1 min before end), save and remove each straight away. Never more than 5 in the list.

## 4. Recipe: Save As a copy, set the time
Loaded: `SiO2_30min_12.7nm*`. Despite the name, step 15 "Do process" reads **03:30.00** (most likely 3 min 30 s; the format is not confirmed), and it has unsaved changes. This is not the plan's `SiO2_etch_10min_12.7nm min`. Its settings do match the baseline: MFC01 5 sccm, MFC04 CF4 25 sccm, 0.01 Torr, bias 20 W, ICP 100 W, auto-tune on both, PID on.

1. Recipe > **Edit**. Select step 15 (`WaitFor: 03:30.00`, comment "Do process"). **Read the field/unit labels in the edit dialog before typing** (hours, minutes, seconds?) and photograph the dialog. Set **10 minutes**. Change nothing else. OK.
2. **Save As** > `S1_SiO2_10min_2026-12-02`. Not Save.
3. Check: the title shows the new name with no `*`, and step 15 shows 10 minutes in the same format as before (expected `WaitFor: 10:00.00`). Photograph steps 0-24.
4. Run time rule (plan section 6) with your measured centre thickness d0: **<= 120 nm -> 10:00** (your ~110 nm wafer). 121-320 nm -> d0 x 0.093 min. At 15 nm/min, 110 nm clears in about 7 min; at 7 nm/min about 40 nm is left and you get an exact rate. Both are good outcomes.
5. **Start a phone timer the moment step 15 begins.** If step 15 is still running at 10:30 on your timer, the time was entered wrong: stop it yourself (Recipe > red stop > stop; Gas: Pressure Control off, flows 0, wait for 0, close MFC valves) and write the time. If it ends early, write the time; that is still a valid rate run.

Things the recipe does that you should expect:
- **Bias turns on at step 7, before you close GV1 and before ICP (step 14).** A glow may start while you throttle. Write two times: first light (OES jump) and the start of step 15. Rate uses first light to RF off; note both.
- Step 8 waits for exactly 0.01 Torr. Close GV1 slowly so you do not overshoot.
- **PID turns on by itself at step 10** and off at step 18. Leave it. Before Run, tap the gear next to Pressure Control and photograph which MFCs are ticked (Cancel, not OK). During the run photograph the actual flows: the PID may push CF4 above 25 sccm.
- The recipe does **not** set substrate height or pulsing. Check Substrate reads 40 mm before Run.

## 5. RF pulsing: leave OFF
Both ICP and Biasing screens show RF Pulsing **Off** (30 Hz, 50% are just stored values, inactive while Off). The recipe has no pulsing step, so it runs whatever the toggle says. The SOP's "20 W bias, 30 Hz" does not prove past runs were pulsed.
- Today: leave Off on both screens (as found). That is continuous 20 W bias.
- Why: turning it on at 50% duty may cut average bias power (up to half) and change the etch rate, so the run would not compare with anything. One variable at a time.
- Photograph both screens right before Run and write "pulsing Off, CW" on the run sheet. A pulsed run is a separate, later experiment.

## 6. Logging already running
Graphs page: Log File `DATALOG_2026-12-02`, 60 spl/min, button shows stop = it is logging. Leave it. Plan step E2 still applies (find the file in `C:\Users\Public\Documents\FLRIE300-C\Data\`, copy, read the header). The OES graph also has a DC Bias axis. Graph buffer is 1 hour: export graphs right after the run.

You are logged in as admin, so plan E5 (Data Log Config) is possible if time allows. Admin can also break things: Cancel, never OK, in config dialogs.

## 7. Then
Continue SESSION_1_PLAN from Block C (Filmetrics) -> D -> E -> F -> G -> H -> I -> J, with two changes:
- Wherever the plan says open `SiO2_etch_10min_12.7nm min` (E1, F3), use **`S1_SiO2_10min_2026-12-02`** instead. Do not Open another recipe before you have done Save As.
- The plan's [VERIFY] / "ask" items on recipe copy, channel edits, exposure, admin login and pulsing are settled by this addendum. Do not wait on anyone. Shutdown order: the stricter SOP 2.2 rules (AV2 open and MECH1 on until the turbo has fully stopped).

Pressure readouts now (6.0E-11 and 1.0E+1 Torr) just mean gauge isolated and chamber above gauge range; normal before pump-down.
